# Claim Flow

Epic weekly free titles use a **two-step** UI in the browser.

## Free games page

URL: `https://store.epicgames.com/en-US/free-games`

Sections:

- **Free Now** — can claim this week (until rotation, usually Thursday ~11:00 AM US Eastern).
- **Coming Soon** — do not claim until start date.

## Per-game product page

| Button | Action |
|--------|--------|
| **In Library** (disabled) | Skip — already owned |
| **Get** | Click → opens **Checkout** modal |
| Checkout **Add to library** | Required second step; total must be **$0** |
| **Coming Soon** | Skip |

## After claim

Reload product page; confirm **In Library** before reporting success.

## Automation script

`skills/epic-free-games-hltb/scripts/claim_epic_free.py` implements this via Camofox API (refs + clicks).

## Policy

- **Never** add payment methods or buy paid items.
- Only weekly **free** giveaways.

## Related

- [[Epic Games Store/Cookies Export]]
- [[Epic Games Store/Weekly Free Games]]