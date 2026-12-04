<script setup>
defineProps({
  message: {
    type: String,
    required: true,
  },
  retryable: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['retry', 'dismiss']);
</script>

<template>
  <div
    class="alert alert-danger d-flex flex-wrap align-items-center justify-content-between gap-2 mb-3"
    role="alert"
  >
    <div class="d-flex align-items-center gap-2">
      <i class="bi bi-exclamation-triangle-fill fs-5" aria-hidden="true"></i>
      <span>{{ message }}</span>
    </div>
    <div class="d-flex align-items-center gap-2">
      <button
        v-if="retryable"
        type="button"
        class="btn btn-sm btn-outline-danger"
        @click="emit('retry')"
      >
        <i class="bi bi-arrow-clockwise me-1"></i>Retry
      </button>
      <button
        type="button"
        class="btn-close"
        aria-label="Close error message"
        @click="emit('dismiss')"
      ></button>
    </div>
  </div>
</template>
