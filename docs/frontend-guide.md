# Frontend Guide (Vue.js 3 + Vite)

This guide explains the Vue 3 architecture in TaskFlow and demonstrates core Composition API concepts using real files in `frontend/src/`.

## Component & Data Flow Diagram

```mermaid
flowchart TD
    App["App.vue"] --> Navbar["AppNavbar.vue"]
    App --> Sidebar["AppSidebar.vue"]
    App --> RouterView["RouterView"]
    App --> Toasts["ToastContainer.vue"]

    RouterView --> Dash["DashboardView.vue"]
    RouterView --> List["TaskListView.vue"]
    RouterView --> Create["CreateTaskView.vue"]
    RouterView --> Edit["EditTaskView.vue"]
    RouterView --> Detail["TaskDetailView.vue"]

    List --> Search["SearchBar.vue"]
    List --> Filter["TaskFilter.vue"]
    List --> Card["TaskCard.vue"]
    List --> Pager["Pagination.vue"]
    List --> Modal["ConfirmationModal.vue"]

    Create --> Form["TaskForm.vue"]
    Edit --> Form

    Dash --> Store["Pinia: useTaskStore"]
    List --> Store
    Create --> Store
    Edit --> Store
    Detail --> Store
    Store --> Service["taskService.js -> api.js (Axios)"]
```

## Key Vue 3 Concepts in Practice

### 1. `<script setup>` (Single-File Components)
Every `.vue` file uses `<script setup>`, Vue 3's concise syntax for the Composition API. Top-level variables and imported components are automatically available in `<template>` without boilerplate `return {}` statements.

### 2. `ref()` vs `reactive()`
- **`ref()`** wraps a single value (boolean, string, number, or array reference). Read/write via `.value` in JavaScript; Vue unwraps it automatically in `<template>`.
  - *Example:* `const mobileMenuOpen = ref(false);` in `src/App.vue`.
- **`reactive()`** wraps a multi-property object directly without `.value`.
  - *Example:* `const form = reactive({ title: '', description: '', priority: 'medium', ... });` in `src/composables/useTaskForm.js`.

### 3. `computed()`
`computed()` creates cached, read-only derived values that automatically recalculate only when their reactive dependencies change.
- *Example:* In `src/composables/useTaskForm.js`:
  ```js
  const titleRemainingChars = computed(() => MAX_TITLE_LENGTH - form.title.trim().length);
  ```
- *Example:* In `src/components/tasks/TaskCard.vue`, `isCompleted` and `overdue` are computed from `props.task`.

### 4. `watch()`
`watch()` runs a callback whenever a reactive source changes—ideal for reacting to prop updates or debouncing input.
- *Example:* In `src/composables/useDebounce.js`, `watch(sourceRef, ...)` waits 300ms after the user stops typing before updating `debouncedValue`.
- *Example:* In `src/composables/useTaskForm.js`, `watch(initialTaskGetter, ...)` populates the edit form once `EditTaskView` finishes fetching the task from Flask.

### 5. Lifecycle Hooks (`onMounted`, `onUnmounted`)
- **`onMounted()`** runs right after a component is inserted into the DOM—the standard place to fetch initial API data (`DashboardView.vue`, `TaskListView.vue`, `EditTaskView.vue`, `TaskDetailView.vue`).
- **`onUnmounted()`** cleans up timers or listeners when a component leaves the page (`useDebounce.js` clears pending `setTimeout` timers).

### 6. `defineProps`, `defineEmits`, and `v-model`
Components follow **props down, events up**:
- **Props** pass data from parent to child (`<TaskCard :task="task" />`).
- **Emits** send user actions from child to parent (`emit('toggle-status', task)`).
- **`v-model`** creates two-way binding on native inputs (`<input v-model="form.title" />`) and custom components (`SearchBar.vue` receives `modelValue` and emits `update:modelValue`).

### 7. Pinia State Management (`src/stores/taskStore.js`)
Pinia holds shared application state (`tasks`, `stats`, `filters`, `pagination`, `loading`, `error`). Because `DashboardView`, `TaskListView`, and `TaskDetailView` all read from the same `useTaskStore()`, completing or deleting a task automatically updates stats across the app.

### 8. Axios Service Layer (`src/services/api.js` & `taskService.js`)
All HTTP calls pass through one Axios instance configured with `VITE_API_BASE_URL` and a response interceptor that converts backend error JSON into clean JavaScript `Error` objects.
