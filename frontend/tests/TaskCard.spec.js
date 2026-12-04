import { describe, expect, it } from 'vitest';
import { mount, RouterLinkStub } from '@vue/test-utils';
import TaskCard from '@/components/tasks/TaskCard.vue';

describe('TaskCard', () => {
  const sampleTask = {
    id: 7,
    title: 'Write frontend unit tests',
    description: 'Use Vitest and Vue Test Utils to test component rendering and events.',
    status: 'pending',
    priority: 'high',
    due_date: '2027-02-01',
  };

  it('renders task title, priority, and status badge', () => {
    const wrapper = mount(TaskCard, {
      props: { task: sampleTask },
      global: {
        stubs: {
          RouterLink: RouterLinkStub,
        },
      },
    });

    expect(wrapper.text()).toContain('Write frontend unit tests');
    expect(wrapper.text()).toContain('High');
    expect(wrapper.text()).toContain('Pending');
  });

  it('emits toggle-status and delete events when buttons are clicked', async () => {
    const wrapper = mount(TaskCard, {
      props: { task: sampleTask },
      global: {
        stubs: {
          RouterLink: RouterLinkStub,
        },
      },
    });

    await wrapper.get('button[aria-label="Mark task as completed"]').trigger('click');
    expect(wrapper.emitted('toggle-status')).toBeTruthy();
    expect(wrapper.emitted('toggle-status')[0][0]).toEqual(sampleTask);

    await wrapper.get('button[aria-label="Delete task"]').trigger('click');
    expect(wrapper.emitted('delete')).toBeTruthy();
    expect(wrapper.emitted('delete')[0][0]).toEqual(sampleTask);
  });
});
