#!/usr/bin/env python3
"""Weekly Epic free-game automation: discover, claim missing, HLTB, markdown report."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

SKILL = Path(os.environ.get("EPIC_SKILL_ROOT", str(Path.home() / ".hermes/skills/epic-free-games-hltb")))
SCRIPTS = SKILL / "scripts"
VENV_PY = Path.home() / ".hermes/hermes-agent/venv/bin/python3"
COOKIES = Path.home() / ".hermes/secrets/epic-cookies.json"
def _resolve_import_script() -> Path:
    env = os.environ.get("EPIC_IMPORT_SCRIPT")
    if env:
        return Path(env)
    hermes = Path.home() / ".hermes/scripts/import_camofox_cookies.py"
    if hermes.is_file():
        return hermes
    repo = Path(__file__).resolve().parents[3] / "scripts/import_camofox_cookies.py"
    if repo.is_file():
        return repo
    return hermes


IMPORT = _resolve_import_script()
CAMOFOX_DIR = Path.home() / "camofox-browser"


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def ensure_camofox() -> str | None:
    import requests

    try:
        requests.get("http://127.0.0.1:9377/health", timeout=5).raise_for_status()
        return None
    except Exception:
        pass
    log = Path.home() / ".hermes/cron/output/camofox-epic.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a") as f:
        subprocess.Popen(
            ["npm", "start"],
            cwd=str(CAMOFOX_DIR),
            stdout=f,
            stderr=subprocess.STDOUT,
        )
    for _ in range(45):
        try:
            requests.get("http://127.0.0.1:9377/health", timeout=3).raise_for_status()
            return None
        except Exception:
            import time

            time.sleep(2)
    return "Camofox did not become healthy on :9377 within ~90s"


def main() -> int:
    errors: list[str] = []
    now = datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M %Z")

    if not COOKIES.is_file():
        print(f"## Epic weekly automation — {now}\n\n**ERROR:** Missing cookies at `{COOKIES}`. Re-export Epic cookies to that path.")
        return 1

    err = ensure_camofox()
    if err:
        errors.append(err)

    try:
        run([str(VENV_PY), str(IMPORT), str(COOKIES)], check=True)
    except subprocess.CalledProcessError as e:
        errors.append(f"Cookie import failed: {e.stderr or e.stdout or e}")

    games: list[dict] = []
    try:
        p = run([str(VENV_PY), str(SCRIPTS / "discover_epic_free.py")], check=False)
        if p.returncode != 0:
            errors.append(f"Discover failed (exit {p.returncode}): {p.stderr or p.stdout}")
        else:
            data = json.loads(p.stdout or "{}")
            if data.get("error") == "not_logged_in":
                errors.append("Epic session expired — re-export cookies to ~/.hermes/secrets/epic-cookies.json")
            games = data.get("games") or []
    except json.JSONDecodeError as e:
        errors.append(f"Discover JSON parse error: {e}")

    claim_results: list[dict] = []
    if games and not any("session expired" in x for x in errors):
        urls = [g["url"] for g in games if g.get("url")]
        if urls:
            try:
                p = run(
                    [str(VENV_PY), str(SCRIPTS / "claim_epic_free.py"), *urls],
                    check=False,
                )
                for line in (p.stdout or "").strip().splitlines():
                    if "\t" in line:
                        url, status = line.split("\t", 1)
                        title = next(
                            (g["title"] for g in games if g.get("url") == url),
                            url,
                        )
                        claim_results.append({"title": title, "url": url, "status": status})
                if p.returncode != 0 and not claim_results:
                    errors.append(f"Claim script failed: {p.stderr or p.stdout}")
            except Exception as e:
                errors.append(f"Claim exception: {e}")

    hltb: list[dict] = []
    titles = [g["title"] for g in games] if games else []
    if titles:
        try:
            p = run([str(VENV_PY), str(SCRIPTS / "hltb_batch.py"), *titles], check=False)
            if p.returncode == 0:
                hltb = json.loads(p.stdout or "[]")
            else:
                errors.append(f"HLTB lookup failed: {p.stderr or p.stdout}")
        except json.JSONDecodeError:
            errors.append("HLTB output was not valid JSON")

    hltb_by_query = {h.get("query", ""): h for h in hltb}

    def status_line(cr: dict) -> str:
        s = cr["status"]
        if s in ("claimed",):
            return "✅ **Redeemed successfully** (was not owned)"
        if s in ("already-owned", "owned"):
            return "📚 **Already owned** — skipped"
        return f"⚠️ **Failed** (`{s}`)"

    lines = [f"## 🎮 Epic weekly automation — {now}", ""]
    if errors:
        lines.append("### Errors")
        for e in errors:
            lines.append(f"- {e}")
        lines.append("")

    if not games:
        lines.append("_No **Free Now** games discovered (page parse empty or Camofox down)._")
    else:
        lines.append("### Free this week")
        lines.append("| Game | Library / redeem | HLTB (main) | HowLongToBeat |")
        lines.append("|------|------------------|-------------|---------------|")
        for g in games:
            title = g["title"]
            cr = next((c for c in claim_results if c["title"] == title), None)
            if cr:
                lib = status_line(cr)
            else:
                lib = "— (not attempted)"
            h = hltb_by_query.get(title, {})
            main_h = h.get("main_story_h")
            main_s = f"{main_h}h" if main_h else "—"
            url = h.get("url", "")
            link = f"[HLTB]({url})" if url else "—"
            lines.append(f"| **{title}** | {lib} | {main_s} | {link} |")
        lines.append("")
        lines.append(
            "Policy: **free weekly titles only** — auto **Get → Add to library** if not owned; **$0** charged."
        )
        lines.append(
            f"Store: https://store.epicgames.com/en-US/free-games"
        )

    print("\n".join(lines))
    return 1 if errors and not claim_results else (0 if not errors else 0)


if __name__ == "__main__":
    raise SystemExit(main())