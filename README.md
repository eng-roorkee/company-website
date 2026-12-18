# Tuliho Meat Marketplace

A full-stack web application for Tuliho Meat, a meat retailer in Mafinga, Tanzania. Customers browse products and services and contact the business (including via WhatsApp); an admin manages the catalogue and moderates feedback. The public interface is in Swahili.

The backend is a FastAPI REST API with JWT-protected admin routes, database migrations, rate limiting, and an automated test suite. The frontend is a React single-page app.

## Features

- Product and service catalogue with admin create, update, and delete
- Price history recorded for products
- Public comments on products, hidden until an admin approves them
- Contact form and newsletter sign-up; messages are readable by admins only
- Anonymous page-interaction tracking, shown on the admin dashboard
- Admin login with JWT access tokens and bcrypt-hashed passwords
- Image upload restricted to admins, with type, content, and size validation
- Per-client rate limiting on the API

## Architecture

```mermaid
flowchart LR
    Browser[React SPA<br/>Vite, Tailwind] -->|HTTPS + JWT| API[FastAPI<br/>/api/v1]
    API --> ORM[SQLAlchemy models<br/>Alembic migrations]
    ORM --> DB[(SQLite by default)]
    API --> Files[static/uploads]
```

The backend follows a layered layout: `api/v1/endpoints` (routing), `core` (config, security, auth dependencies), `models` (database tables), `schemas` (Pydantic request and response models).

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy 2, Alembic, Pydantic v2, python-jose, passlib/bcrypt, slowapi |
| Frontend | React 19, Vite, Tailwind CSS 4, Framer Motion, Axios |
| Database | SQLite by default; set `DATABASE_URL` to use another database (install its driver) |
| Testing | pytest (backend), Vitest (frontend) |
| Tooling | Docker, GitHub Actions |

## Getting started

### Backend

```bash
cd enterprise_marketplace/backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env          # then set SECRET_KEY
alembic upgrade head
uvicorn main:app --reload     # http://localhost:8000/docs
```

Generate a secret key with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.

### Create the first admin (development only)

Set `ALLOW_SEED=true` in `.env`, restart the server, and call `POST /api/v1/auth/seed`. It creates the user `admin` with the fixed password `admin123`. Change that password straight away and set `ALLOW_SEED=false` again; never enable seeding on a public deployment.

### Frontend

```bash
cd enterprise_marketplace/frontend
npm install
npm run dev                   # http://localhost:5173
```

### Docker (development)

```bash
cp enterprise_marketplace/backend/.env.example enterprise_marketplace/backend/.env
cd enterprise_marketplace
docker compose -f deployments/docker-compose.yml up --build
```

## API overview

Interactive documentation is served at `/docs`. All paths are under `/api/v1`.

| Resource | Public | Admin only |
|---|---|---|
| `auth` | `POST /auth/login` | |
| `products` | `GET /products`, `GET /products/{id}` | `POST`, `PUT`, `DELETE` |
| `services` | `GET /services`, `GET /services/{id}` | `POST`, `PUT`, `DELETE` |
| `comments` | `GET /comments`, `POST /comments` | `PUT /comments/{id}/approve`, `DELETE /comments/{id}` |
| `contact` | `POST /contact` | `GET /contact` |
| `newsletter` | `POST /newsletter` | |
| `interactions` | `POST /interactions` | `GET /interactions` |
| `price-history` | | `GET /price-history`, `GET /price-history/{product_id}` |
| `upload` | | `POST /upload` |

## Testing

```bash
cd enterprise_marketplace/backend
pytest -q                     # 115 tests
```

The backend suite covers the API endpoints, authentication, models, schemas, configuration, and migrations. It runs in CI on every push and pull request that touches the backend.

The frontend has a Vitest suite (`npm test`) that is currently out of date: it predates the Swahili interface and the cart context, so several component tests fail. Updating it is the next planned task.

## Security notes

- `.env` is not committed; use `.env.example` as a template.
- Admin-only routes require a valid JWT; tokens expire after `ACCESS_TOKEN_EXPIRE_MINUTES` (30 by default).
- Replace the default `SECRET_KEY` before any real deployment.

## Roadmap

- Repair the frontend test suite and add it to CI
- Add a PostgreSQL service and driver to the Docker setup
- Replace the fixed seed password with one supplied through the environment

## License

See [LICENSE](LICENSE).
