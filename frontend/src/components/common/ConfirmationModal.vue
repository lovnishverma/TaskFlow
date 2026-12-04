<script setup>
defineProps({
  show: {
    type: Boolean,
    default: false,
  },
  title: {
    type: String,
    default: 'Confirm Action',
  },
  message: {
    type: String,
    default: 'Are you sure you want to proceed?',
  },
  confirmLabel: {
    type: String,
    default: 'Delete',
  },
  confirmVariant: {
    type: String,
    default: 'danger',
  },
  loading: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['confirm', 'cancel']);
</script>

<template>
  <div v-if="show">
    <div class="modal-backdrop fade show"></div>
    <div
      class="modal fade show d-block"
      tabindex="-1"
      role="dialog"
      aria-modal="true"
      aria-labelledby="confirmationModalTitle"
      @click.self="emit('cancel')"
    >
      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content border-0 shadow">
          <div class="modal-header">
            <h5 id="confirmationModalTitle" class="modal-title fw-semibold">
              {{ title }}
            </h5>
            <button
              type="button"
              class="btn-close"
              aria-label="Close"
              :disabled="loading"
              @click="emit('cancel')"
            ></button>
          </div>
          <div class="modal-body text-secondary">
            {{ message }}
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-light" :disabled="loading" @click="emit('cancel')">
              Cancel
            </button>
            <button
              type="button"
              class="btn"
              :class="`btn-${confirmVariant}`"
              :disabled="loading"
              @click="emit('confirm')"
            >
              <span
                v-if="loading"
                class="spinner-border spinner-border-sm me-1"
                aria-hidden="true"
              ></span>
              {{ confirmLabel }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
