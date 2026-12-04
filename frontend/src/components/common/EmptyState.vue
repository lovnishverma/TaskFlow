<script setup>
defineProps({
  title: {
    type: String,
    default: 'No tasks found',
  },
  description: {
    type: String,
    default: 'Create your first task or adjust your filters to get started.',
  },
  icon: {
    type: String,
    default: 'bi-inbox',
  },
  actionLabel: {
    type: String,
    default: '',
  },
});

const emit = defineEmits(['action']);
</script>

<template>
  <div class="tf-card p-5 text-center">
    <div
      class="d-inline-flex align-items-center justify-content-center rounded-circle bg-light text-secondary mb-3"
      style="width: 64px; height: 64px"
    >
      <i :class="['bi', icon, 'fs-2']" aria-hidden="true"></i>
    </div>
    <h3 class="h5 fw-semibold mb-2">{{ title }}</h3>
    <p class="text-muted mb-4 mx-auto" style="max-width: 420px">
      {{ description }}
    </p>
    <slot name="actions">
      <button v-if="actionLabel" type="button" class="btn btn-primary" @click="emit('action')">
        {{ actionLabel }}
      </button>
    </slot>
  </div>
</template>
