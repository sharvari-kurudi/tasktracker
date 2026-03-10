import apiClient from './api';

const TASK_ENDPOINTS = {
  create: '/tasks',
  getAll: '/tasks',
  getById: (id) => `/tasks/${id}`,
  update: (id) => `/tasks/${id}`,
  updateStatus: (id) => `/tasks/${id}/status`,
  delete: (id) => `/tasks/${id}`,
};

export const taskService = {
  createTask: (taskData) =>
    apiClient.post(TASK_ENDPOINTS.create, taskData),

  getTasks: (filters = {}) =>
    apiClient.get(TASK_ENDPOINTS.getAll, { params: filters }),

  getTaskById: (id) =>
    apiClient.get(TASK_ENDPOINTS.getById(id)),

  updateTask: (id, taskData) =>
    apiClient.put(TASK_ENDPOINTS.update(id), taskData),

  updateTaskStatus: (id, status) =>
    apiClient.patch(TASK_ENDPOINTS.updateStatus(id), { status }),

  deleteTask: (id) =>
    apiClient.delete(TASK_ENDPOINTS.delete(id)),
};
