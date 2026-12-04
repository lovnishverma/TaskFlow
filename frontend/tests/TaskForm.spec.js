import { describe, expect, it } from 'vitest';
import { mount } from '@vue/test-utils';
import TaskForm from '@/components/tasks/TaskForm.vue';

describe('TaskForm', () => {
  it('shows validation error and blocks submission when title is blank', async () => {
    const wrapper = mount(TaskForm, {
      props: {
        submitLabel: 'Create Task',
      },
    });

    await wrapper.get('form').trigger('submit.prevent');

    expect(wrapper.text()).toContain('Task title is required.');
    expect(wrapper.emitted('submit')).toBeFalsy();
  });

  it('emits trimmed payload when form inputs are valid', async () => {
    const wrapper = mount(TaskForm, {
      props: {
        submitLabel: 'Create Task',
      },
    });

    await wrapper.get('#taskTitle').setValue('  Learn Pinia store  ');
    await wrapper.get('#taskDescription').setValue('  Check actions and getters  ');
    await wrapper.get('#taskPriority').setValue('high');
    await wrapper.get('#taskDueDate').setValue('2027-03-10');
    await wrapper.get('form').trigger('submit.prevent');

    const emitted = wrapper.emitted('submit');
    expect(emitted).toBeTruthy();
    expect(emitted[0][0]).toEqual({
      title: 'Learn Pinia store',
      description: 'Check actions and getters',
      priority: 'high',
      status: 'pending',
      due_date: '2027-03-10',
    });
  });

  it('populates fields when initialTask prop is provided', () => {
    const wrapper = mount(TaskForm, {
      props: {
        showStatusField: true,
        initialTask: {
          id: 1,
          title: 'Existing task',
          description: 'Old description',
          priority: 'low',
          status: 'completed',
          due_date: '2027-04-01',
        },
      },
    });

    expect(wrapper.get('#taskTitle').element.value).toBe('Existing task');
    expect(wrapper.get('#taskPriority').element.value).toBe('low');
    expect(wrapper.get('#taskStatus').element.value).toBe('completed');
    expect(wrapper.get('#taskDueDate').element.value).toBe('2027-04-01');
  });
});
