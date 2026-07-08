# Epic free claim via Camofox API

Use when Hermes `browser_*` tools truncate the checkout modal, or for batch claims on **Free Now** URLs.

## Identity

After `import_camofox_cookies.py`, note `user_id` in JSON output (e.g. `hermes_abc123example`). Camofox `GET /tabs?userId=` lists open tabs; Hermes browser tools share the same profile identity.

## Two-step UI (verified)

1. Product page shows `button "Get" [eNN]` and **Free** price.
2. Click **Get** → modal: heading **Checkout**, text **This is free. Add it to your library to get started.**, `button "Add to library" [eMM]`.
3. After **Add to library** → often **Download the Epic Games Launcher** interstitial (still success).
4. Reload product page → `button "In Library" [eNN] [disabled]`.

## Snapshot-driven click pattern

```python
import re, time, requests

def find_ref(snapshot: str, needle: str) -> str | None:
    for line in snapshot.split("\n"):
        if needle in line:
            m = re.search(r"\[e(\d+)\]", line)
            if m:
                return f"e{m.group(1)}"
    return None
```

Sequence per URL:

1. `POST /tabs/{tabId}/navigate` with `url` = product page.
2. `GET /tabs/{tabId}/snapshot?userId=`
3. If `In Library` in snapshot → skip.
4. Click ref for `button "Get"`.
5. Sleep ~3s; snapshot again.
6. Click ref for `Add to library`.
7. Sleep ~4s; navigate same URL; confirm `In Library`.

## Scripts

- `scripts/discover_epic_free.py` — JSON list of **Free Now** `{title, url}` from store snapshot (used by weekly cron).
- `scripts/claim_epic_free.py` — pass one or more Epic `/p/...` URLs; uses existing tab or creates one. Requires Camofox on `:9377` and cookies already imported.

## Ownership states

| Snapshot | Meaning |
|----------|---------|
| `button "Get"` + Free | Not owned — claim |
| `button "In Library" [disabled]` | Owned |
| Coming Soon block only | Not claimable yet |
| Account menu shows username | Session OK |
| Login / Sign In | Re-export cookies |