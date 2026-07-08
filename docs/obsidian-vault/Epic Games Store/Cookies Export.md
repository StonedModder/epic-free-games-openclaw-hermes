# Cookies Export (`cookies.json` required)

Automated Epic **library check** and **free redemption** require a valid browser session. You must provide **`cookies.json`** (or save as `epic-cookies.json`) — **this repo never ships real cookies**.

## Steps

1. Log in at [store.epicgames.com](https://store.epicgames.com/) in a normal browser.
2. Use a cookie export extension (EditThisCookie, Cookie-Editor, etc.).
3. Export **JSON array** format for domains:
   - `.epicgames.com`
   - `store.epicgames.com`
4. Save locally:

   ```bash
   mkdir -p ~/.hermes/secrets
   install -m 600 /path/to/your/export.json ~/.hermes/secrets/epic-cookies.json
   ```

5. Import into Camofox:

   ```bash
   python3 path/to/epic-free-games-openclaw-hermes/scripts/import_camofox_cookies.py \
     ~/.hermes/secrets/epic-cookies.json
   ```

## Example shape only

Repo root: **`cookies.example.json`** — copy structure, replace **all** `value` fields from your export.

## Security

- `chmod 600` on the secrets file.
- **Never** commit, paste in Discord, or attach real exports to issues.
- Re-export if cookies were exposed anywhere.

## Related

- [[Setup/Camofox Browser]]
- [[Epic Games Store/Claim Flow]]