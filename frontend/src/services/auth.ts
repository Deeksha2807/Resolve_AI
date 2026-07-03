import api from './api';

export type UserRole = 'user' | 'technician' | 'admin';

export interface UserResponse {
  id: string;
  email: string;
  full_name: string;
  role: UserRole;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  role: UserRole;
  full_name: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export const authService = {
  async register(full_name: string, email: string, password: string, role: UserRole): Promise<UserResponse> {
    const response = await api.post<UserResponse>('/auth/register', {
      full_name,
      email,
      password,
      role,
    });
    return response.data;
  },

  async login(email: string, password: string): Promise<TokenResponse> {
    const response = await api.post<TokenResponse>('/auth/login', {
      email,
      password,
    });
    return response.data;
  },

  async getMe(): Promise<UserResponse> {
    const response = await api.get<UserResponse>('/users/me');
    return response.data;
  },

  async logout(): Promise<{ detail: string }> {
    const response = await api.post<{ detail: string }>('/auth/logout');
    return response.data;
  },
};
