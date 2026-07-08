# Epic store + browser session (condensed)

## Free games page

- URL: `https://store.epicgames.com/en-US/free-games`
- Blocks: **Free Now** (claim window end date/time), **Coming Soon** (start–end).
- Weekly rotation: typically **Thursday ~11:00 AM US Eastern** (store UI may show 10:00 or 11:00 AM depending on locale).

## When live fetch fails

| Method | Result |
|--------|--------|
| `web_extract` on store URL | Often unavailable (depends on Hermes extract backend). |
| `curl` store HTML | Usually **Cloudflare challenge**, not product data. |
| `web_search` / `browse_page` | Good for **current/next titles** from news mirrors; verify dates against store when Camofox is up. |
| Camofox `browser_navigate` | Authoritative for authenticated + unauthenticated store UI. |

## Camofox before Epic automation

```bash
curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:9377/health   # expect 200
# if down:
cd ~/camofox-browser && npm start   # background; port 9377
```

## Cookie import (Epic)

1. User exports JSON cookie array (extension format).
2. `install -d -m 700 ~/.hermes/secrets`
3. Write `~/.hermes/secrets/epic-cookies.json`, `chmod 600`.
4. `~/.hermes/hermes-agent/venv/bin/python3 ~/.hermes/scripts/import_camofox_cookies.py ~/.hermes/secrets/epic-cookies.json`
5. Never log or repeat cookie `value` fields in chat.

**Discord uploads:** attachments may land as `~/.hermes/cache/documents/doc_*_<filename>.json` — copy into secrets path above.

## HLTB batch (same session)

Run while user fetches cookies:

```bash
python3 ~/.hermes/skills/epic-free-games-hltb/scripts/hltb_batch.py \
  "Title One" "Title Two"
```

Use Hermes venv if needed: `~/.hermes/hermes-agent/venv/bin/pip install howlongtobeatpy`

Weekly wrapper (cron): `~/.hermes/scripts/epic_weekly_automation.sh` — see `references/epic-weekly-cron.md`.