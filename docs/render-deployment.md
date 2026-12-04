# Deploying TaskFlow on Render

This step-by-step guide shows how to deploy **TaskFlow** to **[Render](https://render.com/)** using three connected services:

1. **Render PostgreSQL** – Managed production database.
2. **Render Web Service (`backend/`)** – Python Flask REST API running on Gunicorn.
3. **Render Static Site (`frontend/`)** – Compiled Vue.js 3 single-page application served over Render's CDN.

```mermaid
flowchart LR
    Browser["User Browser"] -->|"HTTPS"| Static["Render Static Site (Vue.js dist/)"]
    Static -->|"Axios REST JSON"| Web["Render Web Service (Flask + Gunicorn)"]
    Web -->|"Internal Database URL"| PG[("Render PostgreSQL")]
```

---

## Prerequisites

- Your TaskFlow code is pushed to GitHub (for example, `https://github.com/lovnishverma/TaskFlow`).
- You have a free or paid **[Render](https://render.com/)** account connected to your GitHub account.

---

## Step 1: Create the PostgreSQL Database

Create the database first so its connection string is ready when you configure the Flask backend.

1. Log in to the **Render Dashboard** and click **New +** → **PostgreSQL**.
2. Fill in the details:
   - **Name:** `taskflow-db`
   - **Database:** `taskflow`
   - **User:** `taskflow`
   - **Region:** Choose the region closest to you (e.g., `Oregon (US West)` or `Singapore`). **Keep all three TaskFlow services in the same region.**
   - **Plan:** **Free** (for learning/portfolio) or Starter.
3. Click **Create Database**.
4. Wait until the status changes to **Available**, then scroll to **Connections** and copy the **Internal Database URL** (it looks like `postgresql://taskflow:...@dpg-.../taskflow`).

> [!NOTE]
> Use the **Internal Database URL** when your Flask Web Service is in the same Render region—it is faster and keeps database traffic inside Render's private network. Note also that [backend/app/config.py](../backend/app/config.py) automatically converts `postgres://` to `postgresql://` if needed.

---

## Step 2: Deploy the Flask Backend (Web Service)

1. In the Render Dashboard, click **New +** → **Web Service**.
2. Select your **TaskFlow** GitHub repository and click **Connect**.
3. Configure the service settings:
   - **Name:** `taskflow-api` (your URL will be `https://taskflow-api.onrender.com` or similar)
   - **Region:** Same region as `taskflow-db`
   - **Branch:** `main`
   - **Root Directory:** `backend`
   - **Runtime:** `Python 3`
   - **Build Command:**
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command:**
     - **With sample tasks seeded automatically (recommended for portfolio/demo):**
       ```bash
       flask db upgrade && flask seed-db --if-empty && gunicorn --bind 0.0.0.0:$PORT run:app
       ```
     - **Without sample seed data (empty production database):**
       ```bash
       flask db upgrade && gunicorn --bind 0.0.0.0:$PORT run:app
       ```
   - **Instance Type:** **Free** (or Starter)

4. Expand **Advanced** → **Environment Variables** and add:

   | Key | Value | Notes |
   | --- | --- | --- |
   | `PYTHON_VERSION` | `3.11.11` | Matches CI & Dockerfile target |
   | `FLASK_APP` | `run.py` | Required so `flask db upgrade` locates the app |
   | `FLASK_ENV` | `production` | Uses `ProductionConfig` (`DEBUG=False`) |
   | `SECRET_KEY` | *(Click "Generate" or paste a 32+ char random string)* | Never reuse the dev key in production |
   | `DATABASE_URL` | *(Paste Internal Database URL from Step 1)* | Connects Flask to PostgreSQL |
   | `CORS_ORIGINS` | `http://localhost:5173` | Temporary placeholder; update in Step 4 |
   | `LOG_LEVEL` | `INFO` | Clean request & error logs |

5. Under **Advanced** → **Health Check Path**, set:
   ```text
   /api/v1/health
   ```
6. Click **Create Web Service**.

### Verify Step 2

Once the deploy log shows `Starting gunicorn` and status turns **Live**, open:

```text
https://<your-backend-service>.onrender.com/api/v1/health
```

You should see:

```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "database": "connected"
  },
  "message": "TaskFlow API is running."
}
```

Copy your live backend URL (for example, `https://taskflow-api.onrender.com`).

---

## Step 3: Deploy the Vue.js Frontend (Static Site)

1. In the Render Dashboard, click **New +** → **Static Site**.
2. Select the same **TaskFlow** GitHub repository and click **Connect**.
3. Configure the build settings:
   - **Name:** `taskflow-web`
   - **Branch:** `main`
   - **Root Directory:** `frontend`
   - **Build Command:**
     ```bash
     npm ci && npm run build
     ```
   - **Publish Directory:** `dist`

4. Add the environment variable:

   | Key | Value |
   | --- | --- |
   | `VITE_API_BASE_URL` | `https://<your-backend-service>.onrender.com/api/v1` |

   > [!IMPORTANT]
   > Include `/api/v1` at the end of `VITE_API_BASE_URL`, and do **not** add a trailing slash.

5. Click **Create Static Site**.

### Configure SPA Routing (Required for Vue Router)

Because TaskFlow uses Vue Router HTML5 history mode (`/tasks`, `/tasks/new`, `/tasks/1`), refreshing the browser on a sub-route would return a 404 unless Render forwards unknown paths to `index.html`:

1. Open your **Static Site** in Render → **Redirects/Rewrites**.
2. Click **Add Rule**:
   - **Source:** `/*`
   - **Destination:** `/index.html`
   - **Action:** `Rewrite`
3. Click **Save Changes**.

Copy your live frontend URL (for example, `https://taskflow-web.onrender.com`).

---

## Step 4: Allow Frontend Origin in Backend CORS

Right now your backend's `CORS_ORIGINS` is still set to `http://localhost:5173`, so the browser will block API requests from your live `.onrender.com` frontend.

1. Open your **Web Service (`taskflow-api`)** in the Render Dashboard.
2. Go to **Environment**.
3. Update `CORS_ORIGINS` to your exact frontend URL (with `https://` and **no trailing slash**):
   ```text
   https://taskflow-web.onrender.com
   ```
   *(If you want both local dev and production allowed, use a comma-separated list: `https://taskflow-web.onrender.com,http://localhost:5173`.)*
4. Click **Save, rebuild, and deploy** (or **Save Changes** if auto-redeploy triggers).

---

## Step 5: Verify the Full-Stack Deployment

1. Open `https://<your-frontend-site>.onrender.com` in your browser.
2. Wait a moment if using Render's Free plan (free Web Services spin down after 15 minutes of inactivity and take ~30–50 seconds to wake up on the first request).
3. Confirm:
   - Top-right navbar badge turns green: **API Connected**.
   - Dashboard shows task statistics and seeded tasks.
   - Navigating to `/tasks`, creating a new task, toggling status, editing, and deleting all persist across page refreshes.
   - Refreshing directly on `/tasks/new` loads the page cleanly without a 404.

---

## Optional: Infrastructure-as-Code (`render.yaml`)

If you prefer creating all three Render services automatically via a Blueprint instead of clicking through the dashboard, you can create a `render.yaml` in the repository root with this configuration:

```yaml
databases:
  - name: taskflow-db
    databaseName: taskflow
    user: taskflow
    plan: free

services:
  - type: web
    name: taskflow-api
    runtime: python
    rootDir: backend
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: flask db upgrade && flask seed-db --if-empty && gunicorn --bind 0.0.0.0:$PORT run:app
    healthCheckPath: /api/v1/health
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.11
      - key: FLASK_APP
        value: run.py
      - key: FLASK_ENV
        value: production
      - key: SECRET_KEY
        generateValue: true
      - key: DATABASE_URL
        fromDatabase:
          name: taskflow-db
          property: connectionString
      - key: CORS_ORIGINS
        value: https://taskflow-web.onrender.com

  - type: web
    name: taskflow-web
    runtime: static
    rootDir: frontend
    buildCommand: npm ci && npm run build
    staticPublishPath: dist
    routes:
      - type: rewrite
        source: /*
        destination: /index.html
    envVars:
      - key: VITE_API_BASE_URL
        value: https://taskflow-api.onrender.com/api/v1
```

*(Note: If Render assigns a randomized suffix to your service URLs, update `CORS_ORIGINS` and `VITE_API_BASE_URL` to match the assigned `.onrender.com` URLs and trigger a manual rebuild on the Static Site.)*

---

## Render Troubleshooting

- **`Error: Could not locate a Flask application` during build/start:** Ensure `FLASK_APP=run.py` is set in the backend Environment Variables and **Root Directory** is set to `backend`.
- **CORS error in browser console:** Double-check `CORS_ORIGINS` on the backend matches your exact frontend URL (`https://...` with no trailing `/`).
- **Frontend still calls `http://localhost:5000`:** Vite bakes `VITE_API_BASE_URL` into the JavaScript bundle at **build time**. After adding or changing `VITE_API_BASE_URL` on Render, trigger **Manual Deploy → Clear build cache & deploy** on the Static Site.
- **404 when refreshing `/tasks` or `/tasks/1`:** Confirm the `/*` → `/index.html` **Rewrite** rule is saved under **Redirects/Rewrites** on the Static Site.
- **First API request times out or takes ~45 seconds:** Normal behavior for Render's Free Web Service tier when waking from sleep; click **Retry** in the UI once the backend finishes booting.
