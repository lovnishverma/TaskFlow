<script setup>
import { computed } from 'vue';

const props = defineProps({
  pagination: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(['page-change']);

const pages = computed(() => {
  const totalPages = props.pagination.pages || 0;
  const list = [];
  for (let i = 1; i <= totalPages; i += 1) {
    list.push(i);
  }
  return list;
});

function goToPage(page) {
  if (page < 1 || page > props.pagination.pages || page === props.pagination.page) {
    return;
  }
  emit('page-change', page);
}
</script>

<template>
  <nav
    v-if="pagination.pages > 1"
    aria-label="Task list pagination"
    class="d-flex flex-wrap align-items-center justify-content-between gap-2 mt-4"
  >
    <span class="small text-muted">
      Page <strong>{{ pagination.page }}</strong> of <strong>{{ pagination.pages }}</strong> ({{
        pagination.total
      }}
      total tasks)
    </span>

    <ul class="pagination pagination-sm mb-0">
      <li class="page-item" :class="{ disabled: !pagination.has_prev }">
        <button
          type="button"
          class="page-link"
          :disabled="!pagination.has_prev"
          @click="goToPage(pagination.page - 1)"
        >
          Previous
        </button>
      </li>

      <li
        v-for="pageNumber in pages"
        :key="pageNumber"
        class="page-item"
        :class="{ active: pageNumber === pagination.page }"
      >
        <button type="button" class="page-link" @click="goToPage(pageNumber)">
          {{ pageNumber }}
        </button>
      </li>

      <li class="page-item" :class="{ disabled: !pagination.has_next }">
        <button
          type="button"
          class="page-link"
          :disabled="!pagination.has_next"
          @click="goToPage(pagination.page + 1)"
        >
          Next
        </button>
      </li>
    </ul>
  </nav>
</template>
