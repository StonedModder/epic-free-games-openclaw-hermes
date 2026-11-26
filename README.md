<!-- unleashedapi -->
<p align="center">
  <a href="https://unleashedapi.com/?utm_source=github&utm_medium=readme&utm_campaign=stonedmodder&utm_content=epic-free-games-openclaw-hermes">
    <img src="https://raw.githubusercontent.com/StonedModder/unleashedapi/main/assets/banner.png" alt="UnleashedAPI — uncensored OpenAI-compatible AI API. Free to start." width="100%">
  </a><br>
  OpenAI-compatible models for agents, with fewer refusals. <a href="https://unleashedapi.com/?utm_source=github&utm_medium=readme&utm_campaign=stonedmodder&utm_content=epic-free-games-openclaw-hermes"><strong>UnleashedAPI</strong></a> — free to start.
</p>

# Epic free games × OpenClaw / Hermes

Public **agent skill** and **Obsidian documentation** for Epic Games Store **weekly free games**: [HowLongToBeat](https://howlongtobeat.com) links, library checks, and **automatic free redemption** (no paid checkout).

Works with:

| Runtime | Browser stack |
|---------|----------------|
| **[Hermes Agent](https://hermes-agent.nousresearch.com/docs)** | Camofox + Hermes `browser_*` or Camofox API scripts |
| **[OpenClaw](https://github.com/openclaw/openclaw)** | [Camofox Browser](https://github.com/jo-inc/camofox-browser) plugin (`camofox_*` tools) |

Cloudflare blocks most cookie-less HTTP to the Epic store. This pack uses a real browser session (Camoufox via Camofox).

| Artifact | Path |
|----------|------|
| Skill | `skills/epic-free-games-hltb/` |
| Weekly automation | `scripts/epic_weekly_automation.sh` → `epic_weekly_run.py` |
| Cookie import | `scripts/import_camofox_cookies.py` |
| Obsidian vault | `docs/obsidian-vault/` → open as vault root in Obsidian |

## Quick start

1. Install **Hermes Agent** or **OpenClaw**, plus **Camofox** (see vault `Setup/`).
2. Clone and install the skill:

   ```bash
   git clone https://github.com/StonedModder/epic-free-games-openclaw-hermes.git
   mkdir -p ~/.hermes/skills/epic-free-games-hltb
   cp -r epic-free-games-openclaw-hermes/skills/epic-free-games-hltb/* ~/.hermes/skills/epic-free-games-hltb/
   cp epic-free-games-openclaw-hermes/scripts/import_camofox_cookies.py ~/.hermes/scripts/
   cp epic-free-games-openclaw-hermes/scripts/epic_weekly_automation.sh ~/.hermes/scripts/
   chmod +x ~/.hermes/scripts/epic_weekly_automation.sh
   ```

3. **Export Epic cookies** (required) — next section.
4. Hermes: `skill_view(name='epic-free-games-hltb')` and run a manual claim or `~/.hermes/scripts/epic_weekly_automation.sh`.

## Required: `cookies.json`

**Automated library checks and free redemption require a browser cookie export.** This repository does **not** include your session.

1. Log in to [Epic Games Store](https://store.epicgames.com/) in Firefox/Chrome (same account you want claimed on).
2. Export cookies for `epicgames.com` / `store.epicgames.com` using an extension (EditThisCookie, Cookie-Editor, etc.) as a **JSON array**.
3. Save locally as `~/.hermes/secrets/epic-cookies.json` (or any path you pass to the import script).
4. Restrict permissions: `chmod 600 ~/.hermes/secrets/epic-cookies.json` and `chmod 700 ~/.hermes/secrets`.
5. Import into Camofox:

   ```bash
   python3 epic-free-games-openclaw-hermes/scripts/import_camofox_cookies.py \
     ~/.hermes/secrets/epic-cookies.json
   ```

See **`cookies.example.json`** for the expected **shape** (placeholder values only). See **`docs/obsidian-vault/Epic Games Store/Cookies Export.md`** for step-by-step notes.

**Never commit** `epic-cookies.json`, `cookies.json`, or any file containing real `value` fields. Re-export and rotate if cookies were shared in chat or logs.

## Weekly automation (optional)

Hermes cron example (no LLM — script stdout is the digest):

| Field | Suggested value |
|-------|------------------|
| `script` | `epic_weekly_automation.sh` (under `~/.hermes/scripts/`) |
| `no_agent` | `true` |
| `schedule` | `10 11 * * 4` (Thursday **11:10 AM** in `America/New_York`) |
| `deliver` | Your Discord/Telegram channel ID + `local` |

Details: `skills/epic-free-games-hltb/references/epic-weekly-cron.md`.

## Obsidian documentation

Open **`docs/obsidian-vault/`** as an Obsidian vault (standard shareable notes alongside the skill):

- **Start:** `00 - Start Here.md` or `Home.md`
- **Cookies:** `Epic Games Store/Cookies Export.md`
- **Claim flow:** `Epic Games Store/Claim Flow.md`
- **HLTB:** `HowLongToBeat/Lookup.md`
- **OpenClaw + Hermes:** `OpenClaw and Hermes/Installation.md`

## Security

- No cookies, tokens, or session values are stored in this repository.
- See `SECURITY.md` and `.gitignore`.

## License

MIT — see `LICENSE`.