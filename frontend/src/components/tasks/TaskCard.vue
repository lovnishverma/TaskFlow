<script setup>
/**
 * TaskCard displays a single task summary inside a card.
 *
 * Educational note on component communication:
 *   TaskCard does NOT mutate the Pinia store directly. Instead, it receives
 *   `task` via `defineProps` and notifies its parent (`TaskListView`) via
 *   `defineEmits` when the user clicks Toggle, Edit, or Delete.
 */

import { computed } from 'vue';
import {
  capitalizeLabel,
  formatDate,
  getPriorityBadgeClass,
  getStatusBadgeClass,
  isTaskOverdue,
} from '@/utils/formatters';

const props = defineProps({
  task: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(['toggle-status', 'delete']);

const isCompleted = computed(() => props.task.status === 'completed');
const overdue = computed(() => isTaskOverdue(props.task));
</script>

<template>
  <article class="tf-card tf-card-hover p-3 h-100 d-flex flex-column justify-content-between">
    <div>
      <div class="d-flex align-items-start justify-content-between gap-2 mb-2">
        <div class="d-flex align-items-start gap-2 min-w-0">
          <button
            type="button"
            class="btn btn-sm p-0 border-0 mt-1 flex-shrink-0"
            :class="isCompleted ? 'text-success' : 'text-secondary'"
            :aria-label="isCompleted ? 'Mark task as pending' : 'Mark task as completed'"
            :title="isCompleted ? 'Mark as pending' : 'Mark as completed'"
            @click="emit('toggle-status', task)"
          >
            <i class="bi fs-5" :class="isCompleted ? 'bi-check-circle-fill' : 'bi-circle'"></i>
          </button>

          <RouterLink
            :to="`/tasks/${task.id}`"
            class="fw-semibold text-decoration-none text-dark text-break"
            :class="{ 'tf-task-completed-title': isCompleted }"
          >
            {{ task.title }}
          </RouterLink>
        </div>

        <span
          class="badge rounded-pill flex-shrink-0"
          :class="getPriorityBadgeClass(task.priority)"
        >
          {{ capitalizeLabel(task.priority) }}
        </span>
      </div>

      <p v-if="task.description" class="small text-muted mb-3">
        {{
          task.description.length > 110 ? `${task.description.slice(0, 110)}...` : task.description
        }}
      </p>
      <p v-else class="small text-muted fst-italic mb-3">No description provided.</p>
    </div>

    <div class="pt-2 border-top d-flex flex-wrap align-items-center justify-content-between gap-2">
      <div class="d-flex flex-wrap align-items-center gap-2 small">
        <span class="badge rounded-pill" :class="getStatusBadgeClass(task.status)">
          {{ capitalizeLabel(task.status) }}
        </span>

        <span
          class="d-inline-flex align-items-center gap-1"
          :class="overdue ? 'text-danger fw-semibold' : 'text-muted'"
        >
          <i class="bi bi-calendar-event"></i>
          <span>{{ formatDate(task.due_date) }}</span>
          <span v-if="overdue" class="badge bg-danger-subtle text-danger">Overdue</span>
        </span>
      </div>

      <div class="d-flex align-items-center gap-1">
        <RouterLink
          :to="`/tasks/${task.id}`"
          class="btn btn-sm btn-light text-secondary"
          title="View details"
          aria-label="View task details"
        >
          <i class="bi bi-eye"></i>
        </RouterLink>
        <RouterLink
          :to="`/tasks/${task.id}/edit`"
          class="btn btn-sm btn-light text-primary"
          title="Edit task"
          aria-label="Edit task"
        >
          <i class="bi bi-pencil"></i>
        </RouterLink>
        <button
          type="button"
          class="btn btn-sm btn-light text-danger"
          title="Delete task"
          aria-label="Delete task"
          @click="emit('delete', task)"
        >
          <i class="bi bi-trash"></i>
        </button>
      </div>
    </div>
  </article>
</template>
