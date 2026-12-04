# Docker & Deployment Guide

Local development does **not** require Docker—you can run Flask and Vite directly as explained in `docs/getting-started.md`. Once you are comfortable with local development, Docker lets you run the entire production-like stack (**PostgreSQL + Flask/Gunicorn + Nginx/Vue**) with one command.

---

## Part 1: Running with Docker Compose

### 1. Build and Start All Containers

From the repository root (`TaskFlow/`):

```bash
docker compose up --build
```

Run in detached (background) mode:

```bash
docker compose up --build -d
```

What starts up:
- **`taskflow-db`**: PostgreSQL 16 with persistent volume `taskflow_postgres_data`.
- **`taskflow-backend`**: Flask + Gunicorn on port `5000` (automatically runs `flask db upgrade` and `flask seed-db --if-empty`).
- **`taskflow-frontend`**: Nginx serving the compiled Vue production bundle on port `8080`, proxying `/api/*` requests to `backend:5000`.

Open [http://localhost:8080](http://localhost:8080) in your browser!

### 2. Useful Docker Commands

```bash
# View running container status
docker compose ps

# Follow live logs from all services (or a single service)
docker compose logs -f
docker compose logs -f backend

# Stop containers (preserves PostgreSQL data volume)
docker compose down

# Stop containers AND delete the database volume (fresh reset)
docker compose down -v
```

### 3. Configuring Environment Variables for Docker

Docker Compose reads optional variables from a root `.env` file or your shell environment:

```env
POSTGRES_USER=taskflow
POSTGRES_PASSWORD=choose-a-strong-password
POSTGRES_DB=taskflow
SECRET_KEY=generate-a-long-random-hex-string
CORS_ORIGINS=http://localhost:8080
SEED_ON_START=true
```

---

## Part 2: Deploying to Basic Cloud Hosting

Because the frontend and backend are decoupled, you have two straightforward deployment paths:

### Option A: Managed PaaS (Render, Railway, or Fly.io)
For a complete step-by-step Render walkthrough, see [Render Deployment Guide](render-deployment.md).

Summary for any PaaS:
1. **Provision a PostgreSQL database** on your cloud provider and copy its `DATABASE_URL`.
2. **Deploy `backend/` as a Web Service**:
   - Build command: `pip install -r requirements.txt`
   - Start command: `flask db upgrade && gunicorn --bind 0.0.0.0:$PORT run:app`
   - Set environment variables: `FLASK_ENV=production`, `SECRET_KEY` (strong random value), `DATABASE_URL`, and `CORS_ORIGINS=https://your-frontend-domain.com`.
3. **Deploy `frontend/` as a Static Site** (Netlify, Vercel, Cloudflare Pages, or Render Static):
   - Root directory: `frontend`
   - Build command: `npm install && npm run build`
   - Publish directory: `dist`
   - Environment variable: `VITE_API_BASE_URL=https://your-backend-domain.com/api/v1`
   - Add an SPA rewrite rule so all unknown routes serve `/index.html`.

### Option B: Single VPS with Docker Compose
1. Install Docker Engine & Docker Compose plugin on an Ubuntu server.
2. Clone your repo, create a root `.env` with strong `SECRET_KEY` and `POSTGRES_PASSWORD`.
3. Run `docker compose up -d --build`.
4. Place Caddy or Nginx with HTTPS (Let's Encrypt) in front of port `8080`.
