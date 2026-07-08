# Lookup

## Tool

Python package **howlongtobeatpy**:

```bash
pip install howlongtobeatpy
```

Batch script in repo:

```bash
python3 skills/epic-free-games-hltb/scripts/hltb_batch.py "Game A" "Game B"
```

## Output

- URL: `https://howlongtobeat.com/game/{game_id}`
- Hours: `main_story`, `main_extra`, `completionist` (0 = sparse HLTB data)

## Disambiguation

If search returns multiple hits, prefer the PC listing whose **game_name** matches the Epic store title verbatim.

## Related

- [[Epic Games Store/Weekly Free Games]]