<script setup>
/**
 * SearchBar component demonstrating `v-model` + `watch()` + `useDebounce`.
 *
 * Notice how the parent binds `v-model="searchQuery"`, while this component
 * delays emitting updates for 300ms so typing stays smooth without spamming
 * the Flask backend on every keystroke.
 */

import { ref, watch } from 'vue';
import { useDebounce } from '@/composables/useDebounce';

const props = defineProps({
  modelValue: {
    type: String,
    default: '',
  },
  placeholder: {
    type: String,
    default: 'Search tasks by title...',
  },
});

const emit = defineEmits(['update:modelValue']);

const localQuery = ref(props.modelValue);
const debouncedQuery = useDebounce(localQuery, 300);

// Keep local input synchronized if parent resets filters
watch(
  () => props.modelValue,
  (externalValue) => {
    if (externalValue !== localQuery.value) {
      localQuery.value = externalValue;
    }
  },
);

// Emit debounced value up to the parent
watch(debouncedQuery, (value) => {
  if (value !== props.modelValue) {
    emit('update:modelValue', value);
  }
});

function clearSearch() {
  localQuery.value = '';
  emit('update:modelValue', '');
}
</script>

<template>
  <div class="input-group">
    <span class="input-group-text bg-white text-muted border-end-0">
      <i class="bi bi-search" aria-hidden="true"></i>
    </span>
    <input
      v-model="localQuery"
      type="search"
      class="form-control border-start-0"
      :class="{ 'border-end-0': localQuery }"
      :placeholder="placeholder"
      aria-label="Search tasks by title"
    />
    <button
      v-if="localQuery"
      type="button"
      class="btn btn-outline-secondary border-start-0 bg-white text-muted"
      aria-label="Clear search"
      @click="clearSearch"
    >
      <i class="bi bi-x-lg"></i>
    </button>
  </div>
</template>
