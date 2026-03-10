import apiClient from './api';

const AUTH_ENDPOINTS = {
  register: '/auth/register',
  login: '/auth/login',
  refreshToken: '/auth/refresh-token',
  forgotPassword: '/auth/forgot-password',
  resetPassword: '/auth/reset-password',
};

export const authService = {
  register: (email, password, firstName, lastName) =>
    apiClient.post(AUTH_ENDPOINTS.register, {
      email,
      password,
      first_name: firstName,
      last_name: lastName,
    }),

  login: (email, password) =>
    apiClient.post(AUTH_ENDPOINTS.login, { email, password }),

  refreshToken: () =>
    apiClient.post(AUTH_ENDPOINTS.refreshToken),

  forgotPassword: (email) =>
    apiClient.post(AUTH_ENDPOINTS.forgotPassword, { email }),

  resetPassword: (token, newPassword) =>
    apiClient.post(AUTH_ENDPOINTS.resetPassword, { token, password: newPassword }),
};
