import { beforeEach, describe, expect, it, vi } from 'vitest';
import { createPinia, setActivePinia } from 'pinia';
import taskService from '@/services/taskService';
import { useTaskStore } from '@/stores/taskStore';

vi.mock('@/services/taskService', () => ({
  default: {
    getTasks: vi.fn(),
    getStats: vi.fn(),
    getTask: vi.fn(),
    createTask: vi.fn(),
    updateTask: vi.fn(),
    patchTask: vi.fn(),
    deleteTask: vi.fn(),
  },
}));

describe('useTaskStore', () => {
  beforeEach(() => {
    setActivePinia(createPinia());
    vi.clearAllMocks();
  });

  it('fetches tasks and updates pagination state', async () => {
    taskService.getTasks.mockResolvedValue({
      tasks: [{ id: 1, title: 'Test Pinia', status: 'pending', priority: 'medium' }],
      pagination: { page: 1, per_page: 8, total: 1, pages: 1, has_next: false, has_prev: false },
    });

    const store = useTaskStore();
    await store.fetchTasks();

    expect(store.tasks).toHaveLength(1);
    expect(store.hasTasks).toBe(true);
    expect(store.pagination.total).toBe(1);
  });

  it('toggles task status via patchTask and refreshes stats', async () => {
    const pendingTask = { id: 2, title: 'Toggle me', status: 'pending', priority: 'high' };
    const completedTask = { ...pendingTask, status: 'completed' };

    taskService.patchTask.mockResolvedValue(completedTask);
    taskService.getStats.mockResolvedValue({
      total: 1,
      pending: 0,
      completed: 1,
      overdue: 0,
      due_today: 0,
      completion_rate: 100,
      by_status: { pending: 0, completed: 1 },
      by_priority: { high: 1, medium: 0, low: 0 },
    });

    const store = useTaskStore();
    store.tasks = [pendingTask];

    const updated = await store.toggleTaskStatus(pendingTask);

    expect(taskService.patchTask).toHaveBeenCalledWith(2, { status: 'completed' });
    expect(updated.status).toBe('completed');
    expect(store.tasks[0].status).toBe('completed');
    expect(store.stats.completed).toBe(1);
  });

  it('resets page to 1 when filters change', () => {
    const store = useTaskStore();
    store.updateFilters({ page: 3 });
    expect(store.filters.page).toBe(3);

    store.updateFilters({ priority: 'high' });
    expect(store.filters.priority).toBe('high');
    expect(store.filters.page).toBe(1);
  });
});
