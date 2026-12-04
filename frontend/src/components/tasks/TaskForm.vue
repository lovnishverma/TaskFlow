<script setup>
/**
 * Reusable TaskForm component shared by CreateTaskView and EditTaskView.
 *
 * Demonstrates:
 *   - `v-model` two-way binding on form inputs
 *   - `props` for initial data, submit label, and loading state
 *   - `emits` to send validated form payload back to the parent view
 *   - Composable (`useTaskForm`) encapsulating validation and reactive state
 */

import { watch } from 'vue';
import { useTaskForm } from '@/composables/useTaskForm';

const props = defineProps({
  initialTask: {
    type: Object,
    default: null,
  },
  submitLabel: {
    type: String,
    default: 'Save Task',
  },
  submitting: {
    type: Boolean,
    default: false,
  },
  serverErrorDetails: {
    type: Object,
    default: null,
  },
  showStatusField: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['submit', 'cancel']);

const {
  form,
  errors,
  titleRemainingChars,
  descriptionRemainingChars,
  validateField,
  validateAll,
  applyServerErrors,
  toPayload,
} = useTaskForm(() => props.initialTask);

watch(
  () => props.serverErrorDetails,
  (details) => {
    if (details) {
      applyServerErrors(details);
    }
  },
);

function handleSubmit() {
  if (!validateAll()) {
    return;
  }
  emit('submit', toPayload());
}
</script>

<template>
  <form class="tf-card p-4" novalidate @submit.prevent="handleSubmit">
    <div class="mb-3">
      <div class="d-flex justify-content-between align-items-center mb-1">
        <label for="taskTitle" class="form-label fw-semibold mb-0">
          Title <span class="text-danger">*</span>
        </label>
        <small class="text-muted">{{ titleRemainingChars }} characters left</small>
      </div>
      <input
        id="taskTitle"
        v-model="form.title"
        type="text"
        maxlength="150"
        class="form-control"
        :class="{ 'is-invalid': errors.title }"
        placeholder="e.g., Build REST API endpoint for tasks"
        required
        @blur="validateField('title')"
      />
      <div v-if="errors.title" class="invalid-feedback">
        {{ errors.title }}
      </div>
    </div>

    <div class="mb-3">
      <div class="d-flex justify-content-between align-items-center mb-1">
        <label for="taskDescription" class="form-label fw-semibold mb-0">Description</label>
        <small class="text-muted">{{ descriptionRemainingChars }} characters left</small>
      </div>
      <textarea
        id="taskDescription"
        v-model="form.description"
        rows="4"
        maxlength="2000"
        class="form-control"
        :class="{ 'is-invalid': errors.description }"
        placeholder="Add helpful context, acceptance criteria, or learning notes..."
        @blur="validateField('description')"
      ></textarea>
      <div v-if="errors.description" class="invalid-feedback">
        {{ errors.description }}
      </div>
    </div>

    <div class="row g-3 mb-4">
      <div class="col-md-4">
        <label for="taskPriority" class="form-label fw-semibold">Priority</label>
        <select
          id="taskPriority"
          v-model="form.priority"
          class="form-select"
          :class="{ 'is-invalid': errors.priority }"
        >
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
        <div v-if="errors.priority" class="invalid-feedback">
          {{ errors.priority }}
        </div>
      </div>

      <div v-if="showStatusField" class="col-md-4">
        <label for="taskStatus" class="form-label fw-semibold">Status</label>
        <select
          id="taskStatus"
          v-model="form.status"
          class="form-select"
          :class="{ 'is-invalid': errors.status }"
        >
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>
        <div v-if="errors.status" class="invalid-feedback">
          {{ errors.status }}
        </div>
      </div>

      <div :class="showStatusField ? 'col-md-4' : 'col-md-8'">
        <label for="taskDueDate" class="form-label fw-semibold">Due Date</label>
        <input id="taskDueDate" v-model="form.due_date" type="date" class="form-control" />
      </div>
    </div>

    <div class="d-flex flex-wrap justify-content-end gap-2 pt-2 border-top">
      <button type="button" class="btn btn-light" :disabled="submitting" @click="emit('cancel')">
        Cancel
      </button>
      <button type="submit" class="btn btn-primary" :disabled="submitting">
        <span
          v-if="submitting"
          class="spinner-border spinner-border-sm me-1"
          aria-hidden="true"
        ></span>
        {{ submitLabel }}
      </button>
    </div>
  </form>
</template>
