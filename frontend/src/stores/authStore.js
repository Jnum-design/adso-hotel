import { defineStore } from "pinia";
import { getUserProfile, login as loginService, logout as logoutService } from "../services/authServices";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    token: localStorage.getItem("token") || null,
    refreshToken: localStorage.getItem("refresh_token") || null,
    user: null,
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
    isAdmin: (state) => (state.user?.role || "").toLowerCase() === "admin",
  },
  actions: {
    async login(credentials) {
      const data = await loginService(credentials);
      this.token = data.access_token;
      this.refreshToken = data.refresh_token;
      this.user = await getUserProfile();
      return this.user;
    },
    async fetchProfile() {
      if (!this.token) {
        this.user = null;
        return null;
      }
      this.user = await getUserProfile();
      return this.user;
    },
    logout() {
      logoutService();
      this.token = null;
      this.refreshToken = null;
      this.user = null;
    },
  },
});
