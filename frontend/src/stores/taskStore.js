/**
 * Pinia store for centralized Task state management.
 *
 * Why Pinia here:
 *   Both DashboardView and TaskListView need task lists, summary statistics,
 *   filters, and loading/error states. Storing them in Pinia prevents duplicate
 *   API fetches and keeps the UI synchronized when a task is created, toggled,
 *   edited, or deleted.
 */

import { defineStore } from 'pinia';
import { computed, ref } from 'vue';
import taskService from '@/services/taskService';

const DEFAULT_FILTERS = {
  status: '',
  priority: '',
  search: '',
  sort_by: 'created_at',
  order: 'desc',
  page: 1,
  per_page: 8,
};

export const useTaskStore = defineStore('tasks', () => {
  // State (reactive refs)
  const tasks = ref([]);
  const currentTask = ref(null);
  const stats = ref({
    total: 0,
    pending: 0,
    completed: 0,
    overdue: 0,
    due_today: 0,
    completion_rate: 0,
    by_status: { pending: 0, completed: 0 },
    by_priority: { high: 0, medium: 0, low: 0 },
  });
  const pagination = ref({
    page: 1,
    per_page: 8,
    total: 0,
    pages: 0,
    has_next: false,
    has_prev: false,
  });
  const filters = ref({ ...DEFAULT_FILTERS });
  const loading = ref(false);
  const submitting = ref(false);
  const error = ref(null);

  // Getters (computed properties)
  const hasTasks = computed(() => tasks.value.length > 0);
  const hasActiveFilters = computed(() =>
    Boolean(filters.value.status || filters.value.priority || filters.value.search),
  );

  // Actions
  async function fetchTasks(overrideParams = null) {
    loading.value = true;
    error.value = null;
    try {
      const queryParams = overrideParams ? { ...filters.value, ...overrideParams } : filters.value;
      const result = await taskService.getTasks(queryParams);
      tasks.value = result.tasks;
      pagination.value = result.pagination;
    } catch (err) {
      error.value = err.message;
      throw err;
    } finally {
      loading.value = false;
    }
  }

  async function fetchStats() {
    try {
      stats.value = await taskService.getStats();
    } catch (err) {
      error.value = err.message;
      throw err;
    }
  }

  async function fetchTaskById(id) {
    loading.value = true;
    error.value = null;
    try {
      const task = await taskService.getTask(id);
      currentTask.value = task;
      return task;
    } catch (err) {
      error.value = err.message;
      throw err;
    } finally {
      loading.value = false;
    }
  }

  async function createTask(payload) {
    submitting.value = true;
    error.value = null;
    try {
      const created = await taskService.createTask(payload);
      await fetchStats();
      return created;
    } catch (err) {
      error.value = err.message;
      throw err;
    } finally {
      submitting.value = false;
    }
  }

  async function updateTask(id, payload) {
    submitting.value = true;
    error.value = null;
    try {
      const updated = await taskService.updateTask(id, payload);
      tasks.value = tasks.value.map((task) => (task.id === updated.id ? updated : task));
      if (currentTask.value?.id === updated.id) {
        currentTask.value = updated;
      }
      await fetchStats();
      return updated;
    } catch (err) {
      error.value = err.message;
      throw err;
    } finally {
      submitting.value = false;
    }
  }

  async function toggleTaskStatus(task) {
    const nextStatus = task.status === 'completed' ? 'pending' : 'completed';
    const updated = await taskService.patchTask(task.id, { status: nextStatus });

    tasks.value = tasks.value.map((item) => (item.id === updated.id ? updated : item));
    if (currentTask.value?.id === updated.id) {
      currentTask.value = updated;
    }
    await fetchStats();
    return updated;
  }

  async function deleteTask(id) {
    submitting.value = true;
    error.value = null;
    try {
      await taskService.deleteTask(id);
      tasks.value = tasks.value.filter((task) => task.id !== id);
      if (currentTask.value?.id === id) {
        currentTask.value = null;
      }
      await fetchStats();
    } catch (err) {
      error.value = err.message;
      throw err;
    } finally {
      submitting.value = false;
    }
  }

  function updateFilters(partialFilters) {
    filters.value = {
      ...filters.value,
      ...partialFilters,
      // Reset to page 1 whenever filter or search criteria change unless page is explicitly passed
      page: Object.prototype.hasOwnProperty.call(partialFilters, 'page') ? partialFilters.page : 1,
    };
  }

  function resetFilters() {
    filters.value = { ...DEFAULT_FILTERS };
  }

  return {
    tasks,
    currentTask,
    stats,
    pagination,
    filters,
    loading,
    submitting,
    error,
    hasTasks,
    hasActiveFilters,
    fetchTasks,
    fetchStats,
    fetchTaskById,
    createTask,
    updateTask,
    toggleTaskStatus,
    deleteTask,
    updateFilters,
    resetFilters,
  };
});
