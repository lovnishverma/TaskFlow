/**
 * Reusable form state and validation composable for Create/Edit task forms.
 *
 * Educational highlight — Vue 3 Composition API concepts in one place:
 *   - `reactive()`: Holds a multi-field object (`form` and `errors`).
 *   - `ref()`: Holds primitive values (`touched`).
 *   - `computed()`: Derives `titleRemainingChars` and `isValid` automatically.
 *   - `watch()`: Synchronizes the form when editing an asynchronously loaded task.
 */

import { computed, reactive, ref, watch } from 'vue';

const MAX_TITLE_LENGTH = 150;
const MAX_DESCRIPTION_LENGTH = 2000;

export function useTaskForm(initialTaskGetter) {
  const form = reactive({
    title: '',
    description: '',
    priority: 'medium',
    status: 'pending',
    due_date: '',
  });

  const errors = reactive({
    title: '',
    description: '',
    priority: '',
    status: '',
    due_date: '',
  });

  const hasSubmitted = ref(false);

  function populateFromTask(task) {
    form.title = task?.title || '';
    form.description = task?.description || '';
    form.priority = task?.priority || 'medium';
    form.status = task?.status || 'pending';
    form.due_date = task?.due_date || '';
    clearErrors();
  }

  function clearErrors() {
    errors.title = '';
    errors.description = '';
    errors.priority = '';
    errors.status = '';
    errors.due_date = '';
  }

  // Watch the incoming task prop so EditTaskView populates once API data arrives.
  if (typeof initialTaskGetter === 'function') {
    watch(
      initialTaskGetter,
      (newTask) => {
        if (newTask) {
          populateFromTask(newTask);
        }
      },
      { immediate: true },
    );
  }

  const titleRemainingChars = computed(() => MAX_TITLE_LENGTH - form.title.trim().length);
  const descriptionRemainingChars = computed(
    () => MAX_DESCRIPTION_LENGTH - form.description.length,
  );

  function validateField(fieldName) {
    if (fieldName === 'title') {
      const trimmed = form.title.trim();
      if (!trimmed) {
        errors.title = 'Task title is required.';
      } else if (trimmed.length > MAX_TITLE_LENGTH) {
        errors.title = `Title must be ${MAX_TITLE_LENGTH} characters or fewer.`;
      } else {
        errors.title = '';
      }
    }

    if (fieldName === 'description') {
      if (form.description.length > MAX_DESCRIPTION_LENGTH) {
        errors.description = `Description cannot exceed ${MAX_DESCRIPTION_LENGTH} characters.`;
      } else {
        errors.description = '';
      }
    }

    if (fieldName === 'priority') {
      if (!['low', 'medium', 'high'].includes(form.priority)) {
        errors.priority = 'Please select a valid priority.';
      } else {
        errors.priority = '';
      }
    }

    if (fieldName === 'status') {
      if (!['pending', 'completed'].includes(form.status)) {
        errors.status = 'Please select a valid status.';
      } else {
        errors.status = '';
      }
    }
  }

  function validateAll() {
    hasSubmitted.value = true;
    validateField('title');
    validateField('description');
    validateField('priority');
    validateField('status');
    return !errors.title && !errors.description && !errors.priority && !errors.status;
  }

  function applyServerErrors(details) {
    if (!details || typeof details !== 'object') return;
    for (const [field, messages] of Object.entries(details)) {
      if (field in errors && Array.isArray(messages) && messages.length > 0) {
        errors[field] = messages[0];
      }
    }
  }

  function toPayload() {
    return {
      title: form.title.trim(),
      description: form.description.trim(),
      priority: form.priority,
      status: form.status,
      due_date: form.due_date || null,
    };
  }

  return {
    form,
    errors,
    hasSubmitted,
    titleRemainingChars,
    descriptionRemainingChars,
    validateField,
    validateAll,
    applyServerErrors,
    toPayload,
    populateFromTask,
  };
}
