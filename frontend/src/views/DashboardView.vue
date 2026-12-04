<script setup>
/**
 * DashboardView – displays summary statistics, completion progress,
 * priority breakdown, and recent tasks.
 *
 * Demonstrates `onMounted` lifecycle hook, Pinia store actions, and
 * `computed` derived display values.
 */

import { computed, onMounted, ref } from 'vue';
import ErrorMessage from '@/components/common/ErrorMessage.vue';
import LoadingSpinner from '@/components/common/LoadingSpinner.vue';
import { useNotificationStore } from '@/stores/notificationStore';
import { useTaskStore } from '@/stores/taskStore';
import {
  capitalizeLabel,
  formatDate,
  getPriorityBadgeClass,
  getStatusBadgeClass,
  isTaskOverdue,
} from '@/utils/formatters';

const taskStore = useTaskStore();
const notificationStore = useNotificationStore();
const initialLoading = ref(true);
const loadError = ref('');

const statCards = computed(() => [
  {
    label: 'Total Tasks',
    value: taskStore.stats.total,
    icon: 'bi-kanban',
    bgClass: 'bg-primary-subtle text-primary',
  },
  {
    label: 'Pending',
    value: taskStore.stats.pending,
    icon: 'bi-hourglass-split',
    bgClass: 'bg-warning-subtle text-warning-emphasis',
  },
  {
    label: 'Completed',
    value: taskStore.stats.completed,
    icon: 'bi-check2-circle',
    bgClass: 'bg-success-subtle text-success',
  },
  {
    label: 'Overdue',
    value: taskStore.stats.overdue,
    icon: 'bi-exclamation-circle',
    bgClass: 'bg-danger-subtle text-danger',
  },
]);

async function loadDashboard() {
  initialLoading.value = true;
  loadError.value = '';
  try {
    await Promise.all([
      taskStore.fetchStats(),
      taskStore.fetchTasks({ sort_by: 'created_at', order: 'desc', page: 1, per_page: 5 }),
    ]);
  } catch (err) {
    loadError.value = err.message;
  } finally {
    initialLoading.value = false;
  }
}

async function handleQuickToggle(task) {
  try {
    const updated = await taskStore.toggleTaskStatus(task);
    notificationStore.notifySuccess(
      updated.status === 'completed'
        ? `Completed "${updated.title}"`
        : `Reopened "${updated.title}"`,
    );
  } catch (err) {
    notificationStore.notifyError(err.message);
  }
}

onMounted(() => {
  loadDashboard();
});
</script>

<template>
  <section>
    <div class="d-flex flex-wrap justify-content-between align-items-center gap-3 mb-4">
      <div>
        <h1 class="h3 fw-bold mb-1">Dashboard</h1>
        <p class="text-muted mb-0">Track progress, spot overdue items, and jump back into work.</p>
      </div>
      <div class="d-flex gap-2">
        <RouterLink to="/tasks" class="btn btn-outline-secondary">
          <i class="bi bi-list-task me-1"></i>View All Tasks
        </RouterLink>
        <RouterLink to="/tasks/new" class="btn btn-primary">
          <i class="bi bi-plus-lg me-1"></i>Create Task
        </RouterLink>
      </div>
    </div>

    <ErrorMessage
      v-if="loadError"
      :message="loadError"
      retryable
      @retry="loadDashboard"
      @dismiss="loadError = ''"
    />

    <LoadingSpinner v-if="initialLoading" message="Loading dashboard statistics..." />

    <template v-else>
      <div class="row g-3 mb-4">
        <div v-for="card in statCards" :key="card.label" class="col-6 col-xl-3">
          <div class="tf-card p-3 h-100 d-flex align-items-center justify-content-between">
            <div>
              <span class="small text-muted d-block mb-1">{{ card.label }}</span>
              <span class="h3 fw-bold mb-0">{{ card.value }}</span>
            </div>
            <div class="tf-stat-icon" :class="card.bgClass">
              <i :class="['bi', card.icon]" aria-hidden="true"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="row g-4">
        <div class="col-lg-5">
          <div class="tf-card p-4 h-100">
            <h2 class="h6 fw-semibold mb-3">Completion Progress</h2>
            <div class="d-flex justify-content-between align-items-baseline mb-2">
              <span class="small text-muted">
                {{ taskStore.stats.completed }} of {{ taskStore.stats.total }} tasks completed
              </span>
              <span class="fw-bold text-primary">{{ taskStore.stats.completion_rate }}%</span>
            </div>
            <div
              class="progress mb-4"
              role="progressbar"
              :aria-valuenow="taskStore.stats.completion_rate"
              aria-valuemin="0"
              aria-valuemax="100"
              style="height: 10px"
            >
              <div
                class="progress-bar bg-primary"
                :style="{ width: `${taskStore.stats.completion_rate}%` }"
              ></div>
            </div>

            <h3 class="h6 fw-semibold mb-3">Tasks by Priority</h3>
            <ul class="list-group list-group-flush">
              <li class="list-group-item px-0 d-flex justify-content-between align-items-center">
                <span class="badge rounded-pill badge-priority-high">High Priority</span>
                <span class="fw-semibold">{{ taskStore.stats.by_priority.high }}</span>
              </li>
              <li class="list-group-item px-0 d-flex justify-content-between align-items-center">
                <span class="badge rounded-pill badge-priority-medium">Medium Priority</span>
                <span class="fw-semibold">{{ taskStore.stats.by_priority.medium }}</span>
              </li>
              <li class="list-group-item px-0 d-flex justify-content-between align-items-center">
                <span class="badge rounded-pill badge-priority-low">Low Priority</span>
                <span class="fw-semibold">{{ taskStore.stats.by_priority.low }}</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="col-lg-7">
          <div class="tf-card p-4 h-100">
            <div class="d-flex justify-content-between align-items-center mb-3">
              <h2 class="h6 fw-semibold mb-0">Recent Tasks</h2>
              <RouterLink to="/tasks" class="small text-decoration-none">
                See all <i class="bi bi-arrow-right"></i>
              </RouterLink>
            </div>

            <div v-if="taskStore.tasks.length === 0" class="text-center py-4 text-muted">
              <p class="mb-2">No tasks yet.</p>
              <RouterLink to="/tasks/new" class="btn btn-sm btn-primary">
                Create your first task
              </RouterLink>
            </div>

            <div v-else class="list-group list-group-flush">
              <div
                v-for="task in taskStore.tasks"
                :key="task.id"
                class="list-group-item px-0 py-3 d-flex align-items-center justify-content-between gap-2"
              >
                <div class="d-flex align-items-center gap-2 min-w-0">
                  <button
                    type="button"
                    class="btn btn-sm p-0 border-0"
                    :class="task.status === 'completed' ? 'text-success' : 'text-secondary'"
                    :aria-label="
                      task.status === 'completed' ? 'Mark as pending' : 'Mark as completed'
                    "
                    @click="handleQuickToggle(task)"
                  >
                    <i
                      class="bi fs-5"
                      :class="task.status === 'completed' ? 'bi-check-circle-fill' : 'bi-circle'"
                    ></i>
                  </button>

                  <div class="min-w-0">
                    <RouterLink
                      :to="`/tasks/${task.id}`"
                      class="d-block fw-medium text-decoration-none text-dark text-truncate"
                      :class="{ 'tf-task-completed-title': task.status === 'completed' }"
                    >
                      {{ task.title }}
                    </RouterLink>
                    <small :class="isTaskOverdue(task) ? 'text-danger fw-medium' : 'text-muted'">
                      {{ formatDate(task.due_date) }}
                    </small>
                  </div>
                </div>

                <div class="d-flex align-items-center gap-2 flex-shrink-0">
                  <span class="badge rounded-pill" :class="getPriorityBadgeClass(task.priority)">
                    {{ capitalizeLabel(task.priority) }}
                  </span>
                  <span
                    class="badge rounded-pill d-none d-sm-inline-block"
                    :class="getStatusBadgeClass(task.status)"
                  >
                    {{ capitalizeLabel(task.status) }}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </template>
  </section>
</template>
