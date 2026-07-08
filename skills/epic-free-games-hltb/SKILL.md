---
name: epic-free-games-hltb
description: Epic Games Store weekly free giveaways — HLTB links/durations, library check, auto-redeem free titles (no permission prompts), and weekly cron digest. Use for Epic free games, HLTB, claim/redeem, cookies.json, OpenClaw, or Hermes automations.
version: 1.0.0
author: StonedModder
license: MIT
metadata:
  hermes:
    tags: [epic-games, hltb, automation, camofox, openclaw]
    related_skills: [computer-use]
---

# Epic free games + HowLongToBeat

**Public repo:** [epic-free-games-openclaw-hermes](https://github.com/StonedModder/epic-free-games-openclaw-hermes) — works with **[Hermes Agent](https://hermes-agent.nousresearch.com/docs)** and **[OpenClaw](https://github.com/openclaw/openclaw)** (Camofox browser plugin + gateway skills).

**Obsidian pack:** `docs/obsidian-vault/` in the repo → start at `Home.md`.

## Goals

1. Report **current** and **next** Epic weekly free titles (live browse via Camofox when available).
2. For each title, produce a **HowLongToBeat** page link and **Main Story** hours.
3. With user-provided **`cookies.json`** (browser export), check ownership and **Get** only missing **$0** weekly games — **never** purchase.
4. **Default:** redeem missing weekly free games **without asking permission** (interactive or cron). Skip **In Library** / **Coming Soon**.

## Parallel work

While the user exports cookies, run **HLTB** for known giveaway titles immediately (`scripts/hltb_batch.py`).

## HowLongToBeat

```bash
pip install howlongtobeatpy
python3 scripts/hltb_batch.py "Game Title One" "Game Title Two"
```

## Epic library + redeem (`cookies.json` required)

**You must supply your own cookie export** — see README **Required: `cookies.json`** and vault note `Epic Games Store/Cookies Export.md`.

- Save as `~/.hermes/secrets/epic-cookies.json` (mode `600`). **Never** commit or paste values in chat.
- Camofox health: `http://127.0.0.1:9377/health`
- Import: `python3 scripts/import_camofox_cookies.py ~/.hermes/secrets/epic-cookies.json`

**Claim flow:** **Get** → checkout modal **Add to library** ($0) → verify **In Library**.

**Automation:** `scripts/epic_weekly_run.py` via `scripts/epic_weekly_automation.sh` — cron example **Thu 11:10 AM Eastern** (`10 11 * * 4`). See `references/epic-weekly-cron.md`.

## OpenClaw

- Install **Camofox Browser** server ([camofox-browser](https://github.com/jo-inc/camofox-browser)); OpenClaw loads it as a plugin (`openclaw.plugin.json` tools: `camofox_navigate`, `camofox_click`, etc.).
- Copy this skill into your agent skills directory; use the same cookie import script and claim scripts against Camofox `:9377`.
- Hermes users: `cp -r skills/epic-free-games-hltb ~/.hermes/skills/` and `skill_view(name='epic-free-games-hltb')`.

## User-facing report template

See `references/epic-browser-and-sources.md` and Obsidian **Automation/Weekly Digest Template.md**.

## Pitfalls

- **Get ≠ done** — complete **Add to library** in the modal.
- Cloudflare blocks raw `curl` to Epic — use Camofox.
- HLTB search is fuzzy — show matched `game_name`.
- Rotate cookies if they were ever exposed in chat.

## Verification

- HLTB link HTTP 200 and title matches Epic listing.
- After redeem, product page shows in-library or explicit error.