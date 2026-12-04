import { describe, expect, it, vi } from 'vitest';
import { mount } from '@vue/test-utils';
import SearchBar from '@/components/tasks/SearchBar.vue';

describe('SearchBar', () => {
  it('debounces search input before emitting update:modelValue', async () => {
    vi.useFakeTimers();

    const wrapper = mount(SearchBar, {
      props: { modelValue: '' },
    });

    const input = wrapper.get('input[type="search"]');
    await input.setValue('Flask');

    // Should not emit immediately
    expect(wrapper.emitted('update:modelValue')).toBeFalsy();

    // Advance past 300ms debounce delay
    vi.advanceTimersByTime(300);
    await wrapper.vm.$nextTick();

    expect(wrapper.emitted('update:modelValue')).toBeTruthy();
    expect(wrapper.emitted('update:modelValue')[0]).toEqual(['Flask']);

    vi.useRealTimers();
  });
});
