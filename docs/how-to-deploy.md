# How to deploy this application to production

## Assumptions
- Linux Docker host
- Docker containerized application (`docker-compose.yml`)
- Shared `apex-internal` Docker network for the central database
- Each app publishes its own host port (`HOST_PORT`); no reverse proxy required
- A Homer link hub for linking (Traefik is optional and not used by this template)
- Host addresses, ports, and hostnames are recorded locally, not in this repo (see `docs/local/`, untracked)

## Before you deploy
1. Copy `.env.example` to `.env`; set `APP_SLUG`, `HOST_PORT`, and (optional) `BIND_ADDR`.
2. Replace `JWT_SECRET_KEY` and every default password; set `SEED_DEV_ADMIN=false`.

## Add the app to the link hub
1. Pick a free host port and record it in your local port list.
2. Fill in the `hub` block in `app_metadata.json` (group, Font Awesome icon, tag, keywords). The file is served publicly at `/app_metadata.json`, so keep it generic.
3. Deploy with `docker compose up -d --build`, then check `docker ps` shows the backend as `healthy` (`GET {BASE_PATH}/health`).
4. Run `python scripts/hub_entry.py --host <HOST>`, paste the output under its group in the hub's `assets/config.yml`, save, and refresh the hub.
