# Epic weekly cron (Hermes)

## Suggested job

| Field | Value |
|-------|--------|
| Name | Epic weekly free games (auto-redeem + HLTB) |
| script | `epic_weekly_automation.sh` (copy to `~/.hermes/scripts/`) |
| no_agent | `true` (stdout = delivery message) |
| schedule | `10 11 * * 4` — **Thursday 11:10 AM Eastern** (`America/New_York`) |
| deliver | `origin` or `discord:<your-channel-id>,local` |
| cookies | `~/.hermes/secrets/epic-cookies.json` (mode 600) — **required** |

## Pipeline

1. `epic_weekly_automation.sh` — ensures `howlongtobeatpy`, runs `epic_weekly_run.py`.
2. `epic_weekly_run.py` — Camofox bootstrap, cookie import, discover → claim → HLTB → markdown.
3. `discover_epic_free.py` — snapshot `/en-US/free-games`, parse **Free Now**.
4. `claim_epic_free.py` — Get → Add to library → verify In Library.
5. `hltb_batch.py` — main hours + HLTB URLs.

## Recreate (Hermes)

```text
cronjob action=create
  name: Epic weekly free games (auto-redeem + HLTB)
  script: epic_weekly_automation.sh
  no_agent: true
  schedule: 10 11 * * 4
  deliver: origin,local
```

Manual test: `~/.hermes/scripts/epic_weekly_automation.sh`

## Policy

- **Free weekly titles only** — never paid checkout.
- **No permission prompt** when cookies are configured for auto-redeem.