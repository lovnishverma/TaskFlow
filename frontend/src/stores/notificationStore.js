/**
 * Notification store for success, error, and informational toast alerts.
 *
 * Why Pinia here:
 *   Any view or component (creating a task, toggling completion, deleting)
 *   can trigger a toast notification that persists even across route changes!
 */

import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useNotificationStore = defineStore('notifications', () => {
  const notifications = ref([]);
  let nextId = 1;

  function addNotification(message, type = 'success', duration = 3500) {
    const id = nextId++;
    notifications.value.push({ id, message, type });

    if (duration > 0) {
      setTimeout(() => {
        removeNotification(id);
      }, duration);
    }
  }

  function removeNotification(id) {
    notifications.value = notifications.value.filter((item) => item.id !== id);
  }

  function notifySuccess(message) {
    addNotification(message, 'success');
  }

  function notifyError(message) {
    addNotification(message, 'danger', 5000);
  }

  function notifyInfo(message) {
    addNotification(message, 'info');
  }

  return {
    notifications,
    addNotification,
    removeNotification,
    notifySuccess,
    notifyError,
    notifyInfo,
  };
});
