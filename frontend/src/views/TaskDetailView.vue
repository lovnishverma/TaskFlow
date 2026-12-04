<script setup>
import { computed, onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import ConfirmationModal from '@/components/common/ConfirmationModal.vue';
import ErrorMessage from '@/components/common/ErrorMessage.vue';
import LoadingSpinner from '@/components/common/LoadingSpinner.vue';
import { useNotificationStore } from '@/stores/notificationStore';
import { useTaskStore } from '@/stores/taskStore';
import {
  capitalizeLabel,
  formatDate,
  formatDateTime,
  getPriorityBadgeClass,
  getStatusBadgeClass,
  isTaskOverdue,
} from '@/utils/formatters';

const route = useRoute();
const router = useRouter();
const taskStore = useTaskStore();
const notificationStore = useNotificationStore();

const task = ref(null);
const loading = ref(true);
const loadError = ref('');
const showDeleteModal = ref(false);
const deleting = ref(false);

const overdue = computed(() => isTaskOverdue(task.value));

async function loadTask() {
  loading.value = true;
  loadError.value = '';
  try {
    task.value = await taskStore.fetchTaskById(route.params.id);
  } catch (err) {
    loadError.value = err.message;
  } finally {
    loading.value = false;
  }
}

async function handleToggleStatus() {
  if (!task.value) return;
  try {
    const updated = await taskStore.toggleTaskStatus(task.value);
    task.value = updated;
    notificationStore.notifySuccess(
      updated.status === 'completed' ? 'Task marked as completed.' : 'Task marked as pending.',
    );
  } catch (err) {
    notificationStore.notifyError(err.message);
  }
}

async function handleDeleteConfirm() {
  if (!task.value) return;
  deleting.value = true;
  const title = task.value.title;
  try {
    await taskStore.deleteTask(task.value.id);
    notificationStore.notifySuccess(`Deleted "${title}".`);
    router.push('/tasks');
  } catch (err) {
    notificationStore.notifyError(err.message);
    showDeleteModal.value = false;
  } finally {
    deleting.value = false;
  }
}

onMounted(() => {
  loadTask();
});
</script>

<template>
  <section class="mx-auto" style="max-width: 820px">
    <div class="mb-3">
      <RouterLink to="/tasks" class="small text-decoration-none text-muted">
        <i class="bi bi-arrow-left me-1"></i>Back to All Tasks
      </RouterLink>
    </div>

    <LoadingSpinner v-if="loading" message="Loading task..." />

    <ErrorMessage
      v-else-if="loadError"
      :message="loadError"
      retryable
      @retry="loadTask"
      @dismiss="loadError = ''"
    />

    <div v-else-if="task" class="tf-card p-4">
      <div
        class="d-flex flex-wrap justify-content-between align-items-start gap-3 pb-3 border-bottom"
      >
        <div>
          <div class="d-flex flex-wrap align-items-center gap-2 mb-2">
            <span class="badge rounded-pill" :class="getStatusBadgeClass(task.status)">
              {{ capitalizeLabel(task.status) }}
            </span>
            <span class="badge rounded-pill" :class="getPriorityBadgeClass(task.priority)">
              {{ capitalizeLabel(task.priority) }} Priority
            </span>
            <span v-if="overdue" class="badge rounded-pill bg-danger-subtle text-danger">
              Overdue
            </span>
          </div>
          <h1
            class="h3 fw-bold mb-0"
            :class="{ 'tf-task-completed-title': task.status === 'completed' }"
          >
            {{ task.title }}
          </h1>
        </div>

        <div class="d-flex flex-wrap gap-2">
          <button
            type="button"
            class="btn btn-sm"
            :class="task.status === 'completed' ? 'btn-outline-secondary' : 'btn-success'"
            @click="handleToggleStatus"
          >
            <i
              class="bi me-1"
              :class="task.status === 'completed' ? 'bi-arrow-counterclockwise' : 'bi-check2'"
            ></i>
            {{ task.status === 'completed' ? 'Reopen Task' : 'Mark Completed' }}
          </button>
          <RouterLink :to="`/tasks/${task.id}/edit`" class="btn btn-sm btn-outline-primary">
            <i class="bi bi-pencil me-1"></i>Edit
          </RouterLink>
          <button
            type="button"
            class="btn btn-sm btn-outline-danger"
            @click="showDeleteModal = true"
          >
            <i class="bi bi-trash me-1"></i>Delete
          </button>
        </div>
      </div>

      <div class="py-4">
        <h2 class="h6 text-uppercase text-muted small fw-semibold mb-2">Description</h2>
        <p v-if="task.description" class="mb-0" style="white-space: pre-line">
          {{ task.description }}
        </p>
        <p v-else class="text-muted fst-italic mb-0">No description provided.</p>
      </div>

      <div class="row g-3 pt-3 border-top small text-muted">
        <div class="col-sm-4">
          <strong class="d-block text-dark">Due Date</strong>
          <span :class="{ 'text-danger fw-semibold': overdue }">
            {{ formatDate(task.due_date) }}
          </span>
        </div>
        <div class="col-sm-4">
          <strong class="d-block text-dark">Created At</strong>
          <span>{{ formatDateTime(task.created_at) }}</span>
        </div>
        <div class="col-sm-4">
          <strong class="d-block text-dark">Last Updated</strong>
          <span>{{ formatDateTime(task.updated_at) }}</span>
        </div>
      </div>
    </div>

    <ConfirmationModal
      :show="showDeleteModal"
      title="Delete Task"
      :message="`Are you sure you want to permanently delete '${task?.title}'?`"
      confirm-label="Delete Task"
      :loading="deleting"
      @confirm="handleDeleteConfirm"
      @cancel="showDeleteModal = false"
    />
  </section>
</template>
