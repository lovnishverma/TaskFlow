<script setup>
/**
 * TaskListView – full task directory with search, filters, sorting,
 * pagination, status toggling, and delete confirmation modal.
 */

import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import ConfirmationModal from '@/components/common/ConfirmationModal.vue';
import EmptyState from '@/components/common/EmptyState.vue';
import ErrorMessage from '@/components/common/ErrorMessage.vue';
import LoadingSpinner from '@/components/common/LoadingSpinner.vue';
import Pagination from '@/components/common/Pagination.vue';
import SearchBar from '@/components/tasks/SearchBar.vue';
import TaskCard from '@/components/tasks/TaskCard.vue';
import TaskFilter from '@/components/tasks/TaskFilter.vue';
import { useNotificationStore } from '@/stores/notificationStore';
import { useTaskStore } from '@/stores/taskStore';

const router = useRouter();
const taskStore = useTaskStore();
const notificationStore = useNotificationStore();

const taskToDelete = ref(null);
const deleting = ref(false);

async function loadTasks() {
  try {
    await taskStore.fetchTasks();
  } catch {
    // Error state is stored in taskStore.error for ErrorMessage display
  }
}

function handleFilterUpdate(key, value) {
  taskStore.updateFilters({ [key]: value });
  loadTasks();
}

function handleResetFilters() {
  taskStore.resetFilters();
  loadTasks();
}

function handlePageChange(page) {
  taskStore.updateFilters({ page });
  loadTasks();
}

async function handleToggleStatus(task) {
  try {
    const updated = await taskStore.toggleTaskStatus(task);
    notificationStore.notifySuccess(
      updated.status === 'completed'
        ? `Marked "${updated.title}" as completed.`
        : `Marked "${updated.title}" as pending.`,
    );
  } catch (err) {
    notificationStore.notifyError(err.message);
  }
}

function promptDelete(task) {
  taskToDelete.value = task;
}

async function confirmDelete() {
  if (!taskToDelete.value) return;
  deleting.value = true;
  const title = taskToDelete.value.title;
  try {
    await taskStore.deleteTask(taskToDelete.value.id);
    notificationStore.notifySuccess(`Deleted "${title}".`);
    taskToDelete.value = null;

    // If deleting the last item on page 2+, go back one page cleanly
    if (taskStore.tasks.length === 0 && taskStore.filters.page > 1) {
      taskStore.updateFilters({ page: taskStore.filters.page - 1 });
    }
    await loadTasks();
  } catch (err) {
    notificationStore.notifyError(err.message);
  } finally {
    deleting.value = false;
  }
}

onMounted(() => {
  loadTasks();
});
</script>

<template>
  <section>
    <div class="d-flex flex-wrap justify-content-between align-items-center gap-3 mb-4">
      <div>
        <h1 class="h3 fw-bold mb-1">Tasks</h1>
        <p class="text-muted mb-0">
          Search, filter, prioritize, and manage all tasks stored in the database.
        </p>
      </div>
      <RouterLink to="/tasks/new" class="btn btn-primary">
        <i class="bi bi-plus-lg me-1"></i>New Task
      </RouterLink>
    </div>

    <div class="tf-card p-3 mb-4">
      <div class="row g-3 align-items-center">
        <div class="col-lg-4">
          <SearchBar
            :model-value="taskStore.filters.search"
            @update:model-value="handleFilterUpdate('search', $event)"
          />
        </div>
        <div class="col-lg-8">
          <TaskFilter
            :status="taskStore.filters.status"
            :priority="taskStore.filters.priority"
            :sort-by="taskStore.filters.sort_by"
            :order="taskStore.filters.order"
            :has-active-filters="taskStore.hasActiveFilters"
            @update:status="handleFilterUpdate('status', $event)"
            @update:priority="handleFilterUpdate('priority', $event)"
            @update:sort-by="handleFilterUpdate('sort_by', $event)"
            @update:order="handleFilterUpdate('order', $event)"
            @reset="handleResetFilters"
          />
        </div>
      </div>
    </div>

    <ErrorMessage
      v-if="taskStore.error"
      :message="taskStore.error"
      retryable
      @retry="loadTasks"
      @dismiss="taskStore.error = null"
    />

    <LoadingSpinner v-if="taskStore.loading" message="Fetching tasks from API..." />

    <EmptyState
      v-else-if="!taskStore.hasTasks"
      :title="taskStore.hasActiveFilters ? 'No matching tasks' : 'No tasks yet'"
      :description="
        taskStore.hasActiveFilters
          ? 'Try clearing your search query or switching status/priority filters.'
          : 'Create your first task to start organizing your workflow.'
      "
      :icon="taskStore.hasActiveFilters ? 'bi-funnel' : 'bi-check2-square'"
      :action-label="taskStore.hasActiveFilters ? 'Reset Filters' : 'Create Task'"
      @action="taskStore.hasActiveFilters ? handleResetFilters() : router.push('/tasks/new')"
    />

    <template v-else>
      <div class="row g-3">
        <div v-for="task in taskStore.tasks" :key="task.id" class="col-md-6">
          <TaskCard :task="task" @toggle-status="handleToggleStatus" @delete="promptDelete" />
        </div>
      </div>

      <Pagination :pagination="taskStore.pagination" @page-change="handlePageChange" />
    </template>

    <ConfirmationModal
      :show="Boolean(taskToDelete)"
      title="Delete Task"
      :message="`Are you sure you want to permanently delete '${taskToDelete?.title}'?`"
      confirm-label="Delete Task"
      :loading="deleting"
      @confirm="confirmDelete"
      @cancel="taskToDelete = null"
    />
  </section>
</template>
