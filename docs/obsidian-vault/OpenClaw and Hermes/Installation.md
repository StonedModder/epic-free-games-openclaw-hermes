# Installation

## Hermes Agent

1. Install [Hermes Agent](https://hermes-agent.nousresearch.com/docs).
2. Clone [epic-free-games-openclaw-hermes](https://github.com/StonedModder/epic-free-games-openclaw-hermes).
3. Copy skill + scripts (see repo README).
4. `skill_view(name='epic-free-games-hltb')`.

## OpenClaw

1. Install [OpenClaw](https://github.com/openclaw/openclaw) gateway.
2. Enable **Camofox Browser** plugin ([camofox-browser](https://github.com/jo-inc/camofox-browser)) — provides `camofox_navigate`, `camofox_click`, `camofox_import_cookies`, etc.
3. Copy `skills/epic-free-games-hltb` into your OpenClaw skills directory (same SKILL.md workflow).
4. Use `scripts/import_camofox_cookies.py` + claim scripts against `http://127.0.0.1:9377`.

Both runtimes share:

- Camofox on port **9377**
- User-supplied **`cookies.json`** (see [[Epic Games Store/Cookies Export]])
- Same Python helpers under `skills/epic-free-games-hltb/scripts/`

## Related

- [[Setup/Prerequisites]]
- [[Setup/Camofox Browser]]