// src/stores/auth.js
import { defineStore } from 'pinia';
import { login, register, getCurrentUser } from '@/api/auth';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('authToken') || null
  }),
  actions: {
    async login(credentials) {
      const { token, user } = await login(credentials);
      this.token = token;
      this.user = user;
      localStorage.setItem('authToken', token);
    },
    async loadUser() {
      if (this.token) {
        this.user = await getCurrentUser();
      }
    }
  }
});