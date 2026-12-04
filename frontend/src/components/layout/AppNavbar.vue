<script setup>
defineProps({
  apiHealthy: {
    type: Boolean,
    default: true,
  },
});

const emit = defineEmits(['toggle-mobile-menu']);
</script>

<template>
  <header
    class="navbar navbar-expand-lg bg-white border-bottom sticky-top px-3 px-lg-4"
    style="height: 60px"
  >
    <div class="d-flex align-items-center gap-2">
      <button
        type="button"
        class="btn btn-sm btn-outline-secondary d-lg-none"
        aria-label="Toggle navigation menu"
        @click="emit('toggle-mobile-menu')"
      >
        <i class="bi bi-list fs-5"></i>
      </button>

      <RouterLink
        to="/"
        class="navbar-brand d-flex align-items-center gap-2 fw-bold text-dark mb-0"
      >
        <span
          class="d-inline-flex align-items-center justify-content-center rounded-2 bg-primary text-white"
          style="width: 32px; height: 32px"
        >
          <i class="bi bi-check2-square"></i>
        </span>
        <span>TaskFlow</span>
      </RouterLink>
    </div>

    <div class="ms-auto d-flex align-items-center gap-3">
      <span
        class="badge rounded-pill d-none d-sm-inline-flex align-items-center gap-1 px-2 py-1"
        :class="apiHealthy ? 'bg-success-subtle text-success' : 'bg-danger-subtle text-danger'"
      >
        <i class="bi bi-circle-fill" style="font-size: 0.5rem"></i>
        {{ apiHealthy ? 'API Connected' : 'API Offline' }}
      </span>

      <RouterLink to="/tasks/new" class="btn btn-primary btn-sm d-flex align-items-center gap-1">
        <i class="bi bi-plus-lg"></i>
        <span>New Task</span>
      </RouterLink>
    </div>
  </header>
</template>
