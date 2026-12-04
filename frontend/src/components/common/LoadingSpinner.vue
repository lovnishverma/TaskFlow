<script setup>
defineProps({
  message: {
    type: String,
    default: 'Loading...',
  },
  compact: {
    type: Boolean,
    default: false,
  },
});
</script>

<template>
  <div
    class="d-flex flex-column align-items-center justify-content-center text-muted"
    :class="compact ? 'py-3' : 'py-5'"
    role="status"
    aria-live="polite"
  >
    <div class="spinner-border text-primary mb-2" aria-hidden="true"></div>
    <span class="small fw-medium">{{ message }}</span>
  </div>
</template>
