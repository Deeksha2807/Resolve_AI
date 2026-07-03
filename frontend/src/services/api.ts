import axios from 'axios';

const api = axios.create({
  // "/api" will map to the Vite dev proxy. For other configs, falls back to env URL
  baseURL: import.meta.env.VITE_API_URL ? `${import.meta.env.VITE_API_URL}` : '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Automatically inject JWT token into HTTP headers if available
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
