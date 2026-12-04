/**
 * Centralized Axios HTTP client.
 *
 * Why this file exists:
 *   Instead of scattering `fetch('http://localhost:5000/...')` across dozens of
 *   Vue components, we configure ONE Axios instance here. Every component or
 *   Pinia store goes through this client, so base URLs, headers, timeouts, and
 *   error normalization are handled in a single place.
 */

import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
    Accept: 'application/json',
  },
});

/**
 * Response interceptor:
 * Normalizes backend error responses so callers always receive a readable
 * Error object with `.message`, `.status`, `.code`, and optional `.details`.
 */
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const normalizedError = new Error(
      error.response?.data?.error?.message ||
        (error.request
          ? 'Cannot reach the Flask backend server. Check that it is running.'
          : error.message || 'An unexpected network error occurred.'),
    );
    normalizedError.status = error.response?.status || null;
    normalizedError.code = error.response?.data?.error?.code || 'NETWORK_ERROR';
    normalizedError.details = error.response?.data?.error?.details || null;

    return Promise.reject(normalizedError);
  },
);

export default apiClient;
