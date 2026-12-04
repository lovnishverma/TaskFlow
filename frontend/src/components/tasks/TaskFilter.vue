<script setup>
defineProps({
  status: {
    type: String,
    default: '',
  },
  priority: {
    type: String,
    default: '',
  },
  sortBy: {
    type: String,
    default: 'created_at',
  },
  order: {
    type: String,
    default: 'desc',
  },
  hasActiveFilters: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits([
  'update:status',
  'update:priority',
  'update:sortBy',
  'update:order',
  'reset',
]);
</script>

<template>
  <div class="row g-2 align-items-center">
    <div class="col-6 col-md-3">
      <select
        :value="status"
        class="form-select"
        aria-label="Filter by status"
        @change="emit('update:status', $event.target.value)"
      >
        <option value="">All Statuses</option>
        <option value="pending">Pending</option>
        <option value="completed">Completed</option>
      </select>
    </div>

    <div class="col-6 col-md-3">
      <select
        :value="priority"
        class="form-select"
        aria-label="Filter by priority"
        @change="emit('update:priority', $event.target.value)"
      >
        <option value="">All Priorities</option>
        <option value="high">High Priority</option>
        <option value="medium">Medium Priority</option>
        <option value="low">Low Priority</option>
      </select>
    </div>

    <div class="col-7 col-md-3">
      <select
        :value="sortBy"
        class="form-select"
        aria-label="Sort tasks by"
        @change="emit('update:sortBy', $event.target.value)"
      >
        <option value="created_at">Sort: Created Date</option>
        <option value="due_date">Sort: Due Date</option>
        <option value="priority">Sort: Priority</option>
        <option value="title">Sort: Title</option>
      </select>
    </div>

    <div class="col-5 col-md-3 d-flex gap-2">
      <select
        :value="order"
        class="form-select"
        aria-label="Sort direction"
        @change="emit('update:order', $event.target.value)"
      >
        <option value="desc">Desc</option>
        <option value="asc">Asc</option>
      </select>

      <button
        v-if="hasActiveFilters"
        type="button"
        class="btn btn-outline-secondary flex-shrink-0"
        title="Reset filters"
        @click="emit('reset')"
      >
        <i class="bi bi-arrow-counterclockwise"></i>
      </button>
    </div>
  </div>
</template>
