# Weekly Cron

Hermes **no_agent** cron runs `epic_weekly_automation.sh` on a schedule; stdout is the user-facing digest.

## Suggested schedule

`10 11 * * 4` — **Thursday 11:10 AM Eastern** (after the usual 11:00 drop).

## Digest contents

- Errors (Camofox down, missing **cookies.json**, expired session)
- Per game: **Already owned** / **Redeemed** / **Failed**
- **HLTB** main hours + links

## Setup

See skill reference `references/epic-weekly-cron.md` in the repo.

## Related

- [[Automation/Weekly Digest Template]]
- [[Epic Games Store/Cookies Export]]