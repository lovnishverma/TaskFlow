/**
 * Debounce composable demonstrating `ref()` and `watch()`.
 *
 * Why this exists:
 *   When a user types "Flask" into the search box, we do NOT want to send
 *   5 separate HTTP requests ("F", "Fl", "Fla", "Flas", "Flask"). Waiting
 *   300ms after the user stops typing keeps both the UI and server snappy.
 */

import { onUnmounted, ref, watch } from 'vue';

export function useDebounce(sourceRef, delayMs = 300) {
  const debouncedValue = ref(sourceRef.value);
  let timerId = null;

  watch(sourceRef, (newValue) => {
    if (timerId) {
      clearTimeout(timerId);
    }
    timerId = setTimeout(() => {
      debouncedValue.value = newValue;
    }, delayMs);
  });

  onUnmounted(() => {
    if (timerId) {
      clearTimeout(timerId);
    }
  });

  return debouncedValue;
}
