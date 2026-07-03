# Portfolium

> Create your professional portfolio in minutes.

Portfolium is an AI-powered portfolio builder: upload your CV (PDF/DOCX) and get a
beautiful, SEO-friendly portfolio website with a public URL — no code, no design
skills needed.

**Live:** https://portfolium.io.vn

## Features (MVP)

- 🔐 Email registration & JWT auth
- 🤖 **AI CV import** — parses PDF/DOCX résumés into structured portfolio data
  (uses any OpenAI-compatible endpoint, with a heuristic fallback when no AI is configured)
- ✍️ **AI bio generator** with style presets
- 🧱 Section builder — hero, about, skills, experience, projects, education, contact — with reordering
- 🎨 3 themes: Modern, Minimal, Dark
- 🌍 Public portfolio pages at `/u/{slug}`
- 📈 Analytics — views, daily trend, top referrers
- ✉️ Spam-protected contact form with a message inbox

## Stack

| Layer    | Tech                                        |
|----------|---------------------------------------------|
| Frontend | Vue 3 (Options API), Vue Router, Vite, Nginx |
| Backend  | Python, FastAPI, SQLAlchemy 2               |
| Database | PostgreSQL                                   |
| Infra    | Docker Compose, Traefik (TLS via Let's Encrypt) |

## Project layout

```
portfolium/
├── backend/            # FastAPI app
│   └── app/
│       ├── routers/    # auth, portfolios, public
│       └── services/   # CV parser, AI client
├── frontend/           # Vue 3 SPA (Options API)
│   └── src/
│       ├── views/      # landing, auth, dashboard, editor, public
│       └── components/ # nav, portfolio renderer (themes)
└── docker-compose.yml
```

## Running locally

```bash
# 1. Backend env
cp backend/.env.example backend/.env   # then edit values

# 2. Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload          # http://localhost:8000 (needs a Postgres)

# 3. Frontend
cd ../frontend
npm install
npm run dev                            # http://localhost:3001, proxies /api → :8000
```

## Deployment

The compose file expects two external Docker networks (`backend` with a Postgres
reachable as `postgres_db`, and `coolify` where Traefik routes traffic):

```bash
docker compose up -d --build
```

Traefik picks up the `web` service via labels and serves
`https://portfolium.io.vn` with an automatic Let's Encrypt certificate.

## API overview

- `POST /api/auth/register` · `POST /api/auth/login` · `GET /api/auth/me`
- `GET|POST /api/portfolios` · `GET|PATCH|DELETE /api/portfolios/{id}`
- `POST /api/portfolios/{id}/import-cv` — upload PDF/DOCX
- `POST /api/portfolios/{id}/generate-bio`
- `GET /api/portfolios/{id}/analytics` · `GET /api/portfolios/{id}/messages`
- `GET /api/public/{slug}` · `POST /api/public/{slug}/contact`

Interactive docs at `/api/docs` (FastAPI Swagger UI).
