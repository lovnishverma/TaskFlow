import { beforeEach, describe, expect, it, vi } from 'vitest';
import apiClient from '@/services/api';
import taskService from '@/services/taskService';

vi.mock('@/services/api', () => ({
  default: {
    get: vi.fn(),
    post: vi.fn(),
    put: vi.fn(),
    patch: vi.fn(),
    delete: vi.fn(),
  },
}));

describe('taskService', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('getTasks strips empty query parameters and returns tasks + pagination', async () => {
    apiClient.get.mockResolvedValue({
      data: {
        success: true,
        data: [{ id: 1, title: 'Sample task' }],
        meta: {
          pagination: {
            page: 1,
            per_page: 8,
            total: 1,
            pages: 1,
            has_next: false,
            has_prev: false,
          },
        },
      },
    });

    const result = await taskService.getTasks({
      status: '',
      priority: 'high',
      search: undefined,
      page: 1,
    });

    expect(apiClient.get).toHaveBeenCalledWith('/tasks', {
      params: { priority: 'high', page: 1 },
    });
    expect(result.tasks).toHaveLength(1);
    expect(result.pagination.total).toBe(1);
  });

  it('createTask posts payload and unwraps response.data.data', async () => {
    const newTask = { id: 10, title: 'New task', priority: 'medium', status: 'pending' };
    apiClient.post.mockResolvedValue({ data: { success: true, data: newTask } });

    const created = await taskService.createTask({ title: 'New task' });
    expect(apiClient.post).toHaveBeenCalledWith('/tasks', { title: 'New task' });
    expect(created).toEqual(newTask);
  });
});
