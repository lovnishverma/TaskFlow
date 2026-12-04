# TaskFlow Frontend (Vue.js 3 + Vite)

The TaskFlow frontend is a responsive Single-Page Application (SPA) built with **Vue 3 (`<script setup>` Composition API)**, **Vue Router**, **Pinia**, **Axios**, and **Bootstrap 5.3**.

## Quick Start (Local Development)

1. **Install Node.js dependencies** (from inside `frontend/`):

   ```bash
   npm install
   ```

2. **Create your `.env` file**:

   ```bash
   copy .env.example .env   # Windows
   cp .env.example .env     # macOS / Linux
   ```

3. **Run the Vite development server**:

   ```bash
   npm run dev
   ```

   Open `http://localhost:5173` in your browser (make sure the Flask backend is running on port `5000`).

## Directory Overview

- `src/assets/styles/` – Bootstrap customizations and design system variables.
- `src/components/common/` – Generic UI components (`Pagination`, `LoadingSpinner`, `ErrorMessage`, `EmptyState`, `ConfirmationModal`).
- `src/components/layout/` – Navigation shell (`AppNavbar`, `AppSidebar`, `ToastContainer`).
- `src/components/tasks/` – Task-specific components (`TaskCard`, `TaskForm`, `TaskFilter`, `SearchBar`).
- `src/composables/` – Reusable Composition API logic (`useTaskForm`, `useDebounce`).
- `src/router/` – Page routes (`Dashboard`, `Tasks`, `Create`, `Details`, `Edit`, `404`).
- `src/services/` – Configured Axios instance and API methods.
- `src/stores/` – Pinia stores (`taskStore`, `notificationStore`).
- `src/utils/` – Date and badge helper functions.
- `src/views/` – Top-level page components.
- `tests/` – Automated Vitest + Vue Test Utils tests.

## Useful Commands

```bash
# Run unit tests
npm run test

# Lint code with ESLint
npm run lint

# Check formatting with Prettier
npm run format:check

# Build optimized production bundle into dist/
npm run build
```
