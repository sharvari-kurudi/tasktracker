import apiClient from './api';

const PROJECT_ENDPOINTS = {
  create: '/projects',
  getAll: '/projects',
  getById: (id) => `/projects/${id}`,
  update: (id) => `/projects/${id}`,
  delete: (id) => `/projects/${id}`,
};

export const projectService = {
  createProject: (projectData) =>
    apiClient.post(PROJECT_ENDPOINTS.create, projectData),

  getProjects: (filters = {}) =>
    apiClient.get(PROJECT_ENDPOINTS.getAll, { params: filters }),

  getProjectById: (id) =>
    apiClient.get(PROJECT_ENDPOINTS.getById(id)),

  updateProject: (id, projectData) =>
    apiClient.put(PROJECT_ENDPOINTS.update(id), projectData),

  deleteProject: (id) =>
    apiClient.delete(PROJECT_ENDPOINTS.delete(id)),
};
