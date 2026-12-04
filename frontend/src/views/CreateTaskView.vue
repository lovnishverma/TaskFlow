<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import ErrorMessage from '@/components/common/ErrorMessage.vue';
import TaskForm from '@/components/tasks/TaskForm.vue';
import { useNotificationStore } from '@/stores/notificationStore';
import { useTaskStore } from '@/stores/taskStore';

const router = useRouter();
const taskStore = useTaskStore();
const notificationStore = useNotificationStore();

const errorMessage = ref('');
const serverErrorDetails = ref(null);

async function handleCreate(payload) {
  errorMessage.value = '';
  serverErrorDetails.value = null;

  try {
    const created = await taskStore.createTask(payload);
    notificationStore.notifySuccess(`Created task "${created.title}".`);
    router.push('/tasks');
  } catch (err) {
    errorMessage.value = err.message;
    serverErrorDetails.value = err.details;
  }
}
</script>

<template>
  <section class="mx-auto" style="max-width: 760px">
    <div class="mb-4">
      <RouterLink to="/tasks" class="small text-decoration-none text-muted d-inline-block mb-2">
        <i class="bi bi-arrow-left me-1"></i>Back to Tasks
      </RouterLink>
      <h1 class="h3 fw-bold mb-1">Create New Task</h1>
      <p class="text-muted mb-0">Fill out the details below to persist a new task in Flask.</p>
    </div>

    <ErrorMessage v-if="errorMessage" :message="errorMessage" @dismiss="errorMessage = ''" />

    <TaskForm
      submit-label="Create Task"
      :submitting="taskStore.submitting"
      :server-error-details="serverErrorDetails"
      @submit="handleCreate"
      @cancel="router.push('/tasks')"
    />
  </section>
</template>
