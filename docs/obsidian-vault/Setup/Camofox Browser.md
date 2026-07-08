# Camofox Browser

## Health check

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:9377/health
```

Expect **200**.

## Start server

```bash
git clone https://github.com/jo-inc/camofox-browser.git
cd camofox-browser && npm install && npm start
```

Default port **9377**. OpenClaw can **autoStart** the plugin with the gateway.

## Cookie import

After exporting **`cookies.json`**:

```bash
python3 scripts/import_camofox_cookies.py ~/.hermes/secrets/epic-cookies.json
```

Set Hermes `browser.camofox.user_id` to match script output if prompted.

## Related

- [[OpenClaw and Hermes/Installation]]
- [[Epic Games Store/Cookies Export]]