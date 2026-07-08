#!/usr/bin/env python3
"""Discover Epic 'Free Now' games via Camofox snapshot and return JSON."""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

import requests

BASE = "http://127.0.0.1:9377"
FREE_URL = "https://store.epicgames.com/en-US/free-games"


def resolve_user_id() -> str:
    sys.path.insert(0, str(Path.home() / ".hermes" / "hermes-agent"))
    from tools.browser_camofox_state import get_camofox_identity  # noqa: E402

    return get_camofox_identity("default")["user_id"]


def ensure_tab(user: str) -> str:
    r = requests.get(f"{BASE}/tabs", params={"userId": user}, timeout=30)
    r.raise_for_status()
    tabs = r.json().get("tabs") or []
    if tabs:
        return tabs[0]["tabId"]
    r = requests.post(
        f"{BASE}/tabs",
        json={"userId": user, "url": FREE_URL},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["tabId"]


def snap(tab: str, user: str) -> str:
    r = requests.get(f"{BASE}/tabs/{tab}/snapshot", params={"userId": user}, timeout=120)
    r.raise_for_status()
    return r.json().get("snapshot") or ""


def parse_free_now(snapshot: str) -> list[dict]:
    """Extract title + absolute product URL from Free Now section."""
    lines = snapshot.split("\n")
    in_free = False
    games: list[dict] = []
    pending_url: str | None = None
    title_re = re.compile(r'heading "([^"]+)" \[level=6\]')
    url_re = re.compile(r"/url: (/p/[^\"\s]+)")

    for line in lines:
        if re.search(r"Free Now", line, re.I) and "Coming Soon" not in line:
            if "heading" in line and "Free Now" in line:
                in_free = True
                continue
            if not in_free and "Free Now" in line:
                in_free = True
                continue
        if in_free and re.search(r"Coming Soon", line, re.I):
            break
        if not in_free:
            continue
        um = url_re.search(line)
        if um:
            pending_url = um.group(1)
        tm = title_re.search(line)
        if tm:
            title = tm.group(1).strip()
            url = pending_url
            if url:
                if not url.startswith("http"):
                    url = "https://store.epicgames.com" + url
                games.append({"title": title, "url": url})
                pending_url = None
            else:
                # title before url in some layouts — keep title for next url
                games.append({"title": title, "url": None})

    # Pair orphan titles with next urls
    fixed: list[dict] = []
    i = 0
    while i < len(games):
        g = games[i]
        if g.get("url"):
            fixed.append({"title": g["title"], "url": g["url"]})
            i += 1
            continue
        if i + 1 < len(games) and games[i + 1].get("url"):
            fixed.append({"title": g["title"], "url": games[i + 1]["url"]})
            i += 2
            continue
        i += 1

    # dedupe by url
    seen = set()
    out = []
    for g in fixed:
        if g["url"] in seen:
            continue
        seen.add(g["url"])
        out.append(g)
    return out


def main() -> int:
    user = resolve_user_id()
    requests.get(f"{BASE}/health", timeout=10).raise_for_status()
    tab = ensure_tab(user)
    requests.post(
        f"{BASE}/tabs/{tab}/navigate",
        json={"userId": user, "url": FREE_URL},
        timeout=120,
    ).raise_for_status()
    time.sleep(4)
    text = snap(tab, user)
    if "Sign In" in text and "Account menu" not in text:
        print(json.dumps({"error": "not_logged_in", "games": []}))
        return 1
    games = parse_free_now(text)
    if not games:
        urls = list(dict.fromkeys(re.findall(r"/url: (/p/[a-z0-9-]+)", text)))[:4]
        games = [
            {"title": u.split("/")[-1], "url": "https://store.epicgames.com" + u}
            for u in urls
        ]
    print(json.dumps({"games": games}, indent=2))
    return 0 if games else 2


if __name__ == "__main__":
    raise SystemExit(main())