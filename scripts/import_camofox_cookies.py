#!/usr/bin/env python3
"""Convert browser-extension JSON cookies and POST to Camofox."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

# Hermes imports when run from venv with hermes-agent on path
sys.path.insert(0, str(Path.home() / ".hermes" / "hermes-agent"))
from tools.browser_camofox_state import get_camofox_identity  # noqa: E402

SAMESITE_MAP = {
    "no_restriction": "None",
    "unspecified": "Lax",
    "lax": "Lax",
    "strict": "Strict",
}


def ext_to_playwright(raw: list) -> list:
    out = []
    for c in raw:
        if not isinstance(c, dict):
            continue
        name, value, domain = c.get("name"), c.get("value"), c.get("domain")
        if not name or value is None or not domain:
            continue
        item = {
            "name": str(name),
            "value": str(value),
            "domain": str(domain),
            "path": c.get("path") or "/",
            "httpOnly": bool(c.get("httpOnly")),
            "secure": bool(c.get("secure", True)),
        }
        ss = c.get("sameSite")
        if isinstance(ss, str):
            mapped = SAMESITE_MAP.get(ss.lower(), ss)
            if mapped in ("Strict", "Lax", "None"):
                item["sameSite"] = mapped
        if not c.get("session") and c.get("expirationDate"):
            item["expires"] = float(c["expirationDate"])
        out.append(item)
    return out


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: import_camofox_cookies.py <cookies.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    data = json.loads(path.read_text())
    cookies = ext_to_playwright(data)
    identity = get_camofox_identity("default")
    user_id = identity["user_id"]
    base = "http://127.0.0.1:9377"
    r = requests.post(
        f"{base}/sessions/{user_id}/cookies",
        json={"cookies": cookies},
        timeout=60,
    )
    print(json.dumps({"user_id": user_id, "status": r.status_code, "body": r.json()}, indent=2))
    return 0 if r.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())