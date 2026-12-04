<script setup>
import { useNotificationStore } from '@/stores/notificationStore';

const notificationStore = useNotificationStore();
</script>

<template>
  <div
    class="toast-container position-fixed bottom-0 end-0 p-3"
    style="z-index: 1080"
    aria-live="polite"
    aria-atomic="true"
  >
    <div
      v-for="item in notificationStore.notifications"
      :key="item.id"
      class="toast show align-items-center border-0 shadow-sm mb-2"
      :class="`text-bg-${item.type}`"
      role="alert"
    >
      <div class="d-flex">
        <div class="toast-body d-flex align-items-center gap-2">
          <i
            class="bi"
            :class="{
              'bi-check-circle-fill': item.type === 'success',
              'bi-exclamation-circle-fill': item.type === 'danger',
              'bi-info-circle-fill': item.type === 'info',
            }"
          ></i>
          <span>{{ item.message }}</span>
        </div>
        <button
          type="button"
          class="btn-close btn-close-white me-2 m-auto"
          aria-label="Dismiss notification"
          @click="notificationStore.removeNotification(item.id)"
        ></button>
      </div>
    </div>
  </div>
</template>
