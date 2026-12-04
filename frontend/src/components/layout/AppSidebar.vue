<script setup>
defineProps({
  mobileOpen: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['close']);

const navItems = [
  { to: '/', label: 'Dashboard', icon: 'bi-speedometer2' },
  { to: '/tasks', label: 'All Tasks', icon: 'bi-list-task' },
  { to: '/tasks/new', label: 'Create Task', icon: 'bi-plus-circle' },
];
</script>

<template>
  <aside
    class="tf-sidebar d-flex flex-column p-3"
    :class="{
      'd-none d-lg-flex': !mobileOpen,
      'position-fixed top-0 start-0 h-100 z-3 shadow': mobileOpen,
    }"
    style="top: 60px"
  >
    <div
      class="d-flex d-lg-none justify-content-between align-items-center mb-3 pb-2 border-bottom"
    >
      <span class="fw-semibold text-secondary small text-uppercase">Navigation</span>
      <button
        type="button"
        class="btn-close"
        aria-label="Close menu"
        @click="emit('close')"
      ></button>
    </div>

    <nav class="nav flex-column gap-1" aria-label="Main navigation">
      <RouterLink
        v-for="item in navItems"
        :key="item.to"
        :to="item.to"
        class="tf-nav-link"
        active-class="active"
        exact-active-class="active"
        @click="emit('close')"
      >
        <i :class="['bi', item.icon]"></i>
        <span>{{ item.label }}</span>
      </RouterLink>
    </nav>

    <div class="mt-auto pt-4">
      <div class="p-3 rounded-3 bg-light border">
        <div class="d-flex align-items-center gap-2 fw-semibold small text-dark mb-1">
          <i class="bi bi-mortarboard text-primary"></i>
          <span>Learning Tip</span>
        </div>
        <p class="small text-muted mb-0">
          Every action here sends a JSON request via Axios to Flask
          <code>/api/v1/tasks</code>. Open DevTools → Network to inspect them!
        </p>
      </div>
    </div>
  </aside>
</template>
