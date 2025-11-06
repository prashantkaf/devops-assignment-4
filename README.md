# Flask Docker + GitHub Actions Assignment

## What this repo contains
A minimal Flask app that reads two environment variables and exposes two routes:
- `/` -> returns `APP_MESSAGE`
- `/health` -> returns `APP_HEALTH`

## Local testing
1. Copy `.env.example` to `.env` and edit if you want different values:
   ```bash
   cp .env.example .env
````

2. Build & run with Docker Compose:

   ```bash
   docker compose up --build
   ```
3. Open [http://localhost:5000/](http://localhost:5000/) and [http://localhost:5000/health](http://localhost:5000/health)
