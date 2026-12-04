<script setup>
import { onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import ErrorMessage from '@/components/common/ErrorMessage.vue';
import LoadingSpinner from '@/components/common/LoadingSpinner.vue';
import TaskForm from '@/components/tasks/TaskForm.vue';
import { useNotificationStore } from '@/stores/notificationStore';
import { useTaskStore } from '@/stores/taskStore';

const route = useRoute();
const router = useRouter();
const taskStore = useTaskStore();
const notificationStore = useNotificationStore();

const task = ref(null);
const loading = ref(true);
const loadError = ref('');
const submitError = ref('');
const serverErrorDetails = ref(null);

async function fetchTask() {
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

async function handleUpdate(payload) {
  submitError.value = '';
  serverErrorDetails.value = null;

  try {
    const updated = await taskStore.updateTask(route.params.id, payload);
    notificationStore.notifySuccess(`Updated task "${updated.title}".`);
    router.push(`/tasks/${updated.id}`);
  } catch (err) {
    submitError.value = err.message;
    serverErrorDetails.value = err.details;
  }
}

onMounted(() => {
  fetchTask();
});
</script>

<template>
  <section class="mx-auto" style="max-width: 760px">
    <div class="mb-4">
      <RouterLink
        :to="`/tasks/${route.params.id}`"
        class="small text-decoration-none text-muted d-inline-block mb-2"
      >
        <i class="bi bi-arrow-left me-1"></i>Back to Task Details
      </RouterLink>
      <h1 class="h3 fw-bold mb-1">Edit Task</h1>
      <p class="text-muted mb-0">Update task details, priority, status, or due date.</p>
    </div>

    <LoadingSpinner v-if="loading" message="Loading task details..." />

    <ErrorMessage
      v-else-if="loadError"
      :message="loadError"
      retryable
      @retry="fetchTask"
      @dismiss="loadError = ''"
    />

    <template v-else-if="task">
      <ErrorMessage v-if="submitError" :message="submitError" @dismiss="submitError = ''" />

      <TaskForm
        :initial-task="task"
        submit-label="Save Changes"
        show-status-field
        :submitting="taskStore.submitting"
        :server-error-details="serverErrorDetails"
        @submit="handleUpdate"
        @cancel="router.push(`/tasks/${task.id}`)"
      />
    </template>
  </section>
</template>
