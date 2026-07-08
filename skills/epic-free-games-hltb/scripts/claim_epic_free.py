#!/usr/bin/env python3
"""Claim Epic Store free games on product URLs via Camofox (cookies must be imported).

Usage:
  claim_epic_free.py <product-url> [url ...]
  claim_epic_free.py --user-id hermes_xxx <url>

Exits 0 if all URLs end In Library or already owned; 1 on failures.
"""
from __future__ import annotations

import re
import sys
import time
import uuid
from pathlib import Path

import requests

BASE = "http://127.0.0.1:9377"
DEFAULT_USER = None  # resolved from import identity file if needed


def resolve_user_id(explicit: str | None) -> str:
    if explicit:
        return explicit
    # Match Hermes camofox identity (same as import_camofox_cookies output)
    sys.path.insert(0, str(Path.home() / ".hermes" / "hermes-agent"))
    from tools.browser_camofox_state import get_camofox_identity  # noqa: E402

    return get_camofox_identity("default")["user_id"]


def snap(tab: str, user: str) -> str:
    r = requests.get(f"{BASE}/tabs/{tab}/snapshot", params={"userId": user}, timeout=120)
    r.raise_for_status()
    return r.json().get("snapshot") or ""


def click(tab: str, user: str, ref: str) -> None:
    r = requests.post(
        f"{BASE}/tabs/{tab}/click",
        json={"userId": user, "ref": ref},
        timeout=60,
    )
    r.raise_for_status()


def find_ref(text: str, *needles: str) -> str | None:
    for line in text.split("\n"):
        if all(n in line for n in needles):
            m = re.search(r"\[e(\d+)\]", line)
            if m:
                return f"e{m.group(1)}"
    return None


def ensure_tab(user: str) -> str:
    r = requests.get(f"{BASE}/tabs", params={"userId": user}, timeout=30)
    r.raise_for_status()
    tabs = r.json().get("tabs") or []
    if tabs:
        return tabs[0]["tabId"]
    r = requests.post(
        f"{BASE}/tabs",
        json={"userId": user, "url": "https://store.epicgames.com/en-US/free-games"},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["tabId"]


def claim_url(tab: str, user: str, url: str) -> str:
    requests.post(
        f"{BASE}/tabs/{tab}/navigate", json={"userId": user, "url": url}, timeout=120
    ).raise_for_status()
    time.sleep(3)
    text = snap(tab, user)
    if "In Library" in text and 'button "Get"' not in text:
        return "already-owned"
    get_ref = find_ref(text, 'button "Get"')
    if not get_ref:
        return "no-get-button"
    click(tab, user, get_ref)
    time.sleep(3)
    text2 = snap(tab, user)
    add_ref = find_ref(text2, "Add to library")
    if not add_ref:
        if "In Library" in text2:
            return "owned"
        return "no-checkout-modal"
    click(tab, user, add_ref)
    time.sleep(4)
    requests.post(
        f"{BASE}/tabs/{tab}/navigate", json={"userId": user, "url": url}, timeout=120
    ).raise_for_status()
    time.sleep(3)
    if "In Library" in snap(tab, user):
        return "claimed"
    return "verify-failed"


def main() -> int:
    args = sys.argv[1:]
    user = None
    if args and args[0] == "--user-id":
        user = args[1]
        args = args[2:]
    urls = [u for u in args if u.startswith("http")]
    if not urls:
        print("usage: claim_epic_free.py [--user-id UID] <epic-product-url> ...", file=sys.stderr)
        return 2
    user = resolve_user_id(user)
    health = requests.get(f"{BASE}/health", timeout=10)
    health.raise_for_status()
    tab = ensure_tab(user)
    failed = []
    for url in urls:
        status = claim_url(tab, user, url)
        print(f"{url}\t{status}")
        if status not in ("claimed", "already-owned", "owned"):
            failed.append((url, status))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())