/**
 * Task API service layer.
 *
 * Why this file exists:
 *   This module maps clean JavaScript functions (`getTasks`, `createTask`, etc.)
 *   to the Flask REST API endpoints. Components never construct URL strings
 *   themselves—making future API changes painless.
 */

import apiClient from './api';

export const taskService = {
  async checkHealth() {
    const response = await apiClient.get('/health');
    return response.data;
  },

  async getTasks(params = {}) {
    // Strip empty query strings so URLs remain clean (e.g., omit ?status=)
    const cleanParams = Object.fromEntries(
      Object.entries(params).filter(
        ([, value]) => value !== '' && value !== null && value !== undefined,
      ),
    );
    const response = await apiClient.get('/tasks', { params: cleanParams });
    return {
      tasks: response.data.data,
      pagination: response.data.meta?.pagination || {
        page: 1,
        per_page: 10,
        total: response.data.data?.length || 0,
        pages: 1,
        has_next: false,
        has_prev: false,
      },
    };
  },

  async getTask(id) {
    const response = await apiClient.get(`/tasks/${id}`);
    return response.data.data;
  },

  async createTask(payload) {
    const response = await apiClient.post('/tasks', payload);
    return response.data.data;
  },

  async updateTask(id, payload) {
    const response = await apiClient.put(`/tasks/${id}`, payload);
    return response.data.data;
  },

  async patchTask(id, payload) {
    const response = await apiClient.patch(`/tasks/${id}`, payload);
    return response.data.data;
  },

  async deleteTask(id) {
    await apiClient.delete(`/tasks/${id}`);
  },

  async getStats() {
    const response = await apiClient.get('/tasks/stats');
    return response.data.data;
  },
};

export default taskService;
