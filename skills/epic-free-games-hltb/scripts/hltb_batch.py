#!/usr/bin/env python3
"""Batch HowLongToBeat lookup for Epic (or any) game titles.

Usage:
  python3 hltb_batch.py "Game A" "Game B"
  echo -e "Game A\nGame B" | python3 hltb_batch.py

Requires: pip install howlongtobeatpy
Output: JSON array to stdout.
"""
from __future__ import annotations

import json
import sys


def pick_best(title: str, results):
    if not results:
        return None
    norm = title.lower().strip()
    for r in results:
        if r.game_name.lower().strip() == norm:
            return r
    return results[0]


def lookup(title: str) -> dict:
    from howlongtobeatpy import HowLongToBeat

    h = HowLongToBeat()
    results = h.search(title) or []
    pick = pick_best(title, results)
    if not pick:
        return {"query": title, "error": "no_match"}
    return {
        "query": title,
        "game_name": pick.game_name,
        "game_id": pick.game_id,
        "url": f"https://howlongtobeat.com/game/{pick.game_id}",
        "main_story_h": pick.main_story,
        "main_extra_h": pick.main_extra,
        "completionist_h": pick.completionist,
    }


def main() -> int:
    titles = [a for a in sys.argv[1:] if a.strip()]
    if not titles:
        titles = [line.strip() for line in sys.stdin if line.strip()]
    if not titles:
        print("usage: hltb_batch.py <title> [title ...]", file=sys.stderr)
        return 2
    print(json.dumps([lookup(t) for t in titles], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())