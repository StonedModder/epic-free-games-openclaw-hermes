# Security policy

## Reporting

Open a GitHub issue for vulnerabilities in **this repo’s docs or scripts**—not for Epic Games platform bugs.

## What must never be committed

- `cookies.json`, `epic-cookies.json`, or any browser export containing session **values**
- API keys, passwords, payment data
- Screenshots of DevTools → Application → Cookies with visible values

## Pre-publish checklist (maintainers)

```bash
rg -i 'EPIC_BEARER|EPIC_SSO|EPIC_SESSION|cf_clearance=' --glob '!SECURITY.md' --glob '!cookies.example.json' .
```

Documentation may mention cookie **names** and paths like `~/.hermes/secrets/` — not real values.