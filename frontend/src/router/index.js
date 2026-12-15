import { createRouter, createWebHistory } from "vue-router";
// Layouts
import PublicLayout from "../layouts/PublicLayout.vue";
import AuthLayout from "../layouts/AuthLayout.vue";
import AdminLayout from "../layouts/AdminLayout.vue";
// Views
import HomeView from "../views/public/HomeView.vue";
import RoomsPublicView from "../views/public/RoomsPublicView.vue";
import RoomDetailView from "../views/public/RoomDetailView.vue";
import GalleryView from "../views/public/GalleryView.vue";
import LoginView from "../views/auth/LoginView.vue";
import { getUserProfile } from "../services/authServices";

const routes = [
  // P?BLICO
  {
    path: "/",
    component: PublicLayout,
    children: [
      { path: "", alias: "home", name: "home", component: HomeView },
      { path: "gallery", name: "home-gallery", component: GalleryView },
      { path: "rooms", name: "rooms", component: RoomsPublicView },
      { path: "rooms/:room_id", name: "room-detail", component: RoomDetailView },
    ],
  },
  // AUTH
  {
    path: "/",
    component: AuthLayout,
    children: [
      { path: "login", name: "login", component: LoginView, meta: { guestOnly: true } },
      { path: "register", name: "register", component: () => import("../views/auth/RegisterView.vue"), meta: { guestOnly: true } },
      { path: "forgot-password", name: "forgot-password", component: () => import("../views/auth/ForgotPasswordView.vue"), meta: { guestOnly: true } },
      { path: "reset-password", name: "reset-password", component: () => import("../views/auth/ResetPasswordView.vue"), meta: { guestOnly: true } },
    ],
  },
  // ADMIN
  {
    path: "/admin",
    component: AdminLayout,
    redirect: "/admin/dashboard",
    meta: { requiresAuth: true, requiresAdmin: true },
    children: [
      {
        path: "dashboard",
        name: "admin-dashboard",
        component: () => import("../views/admin/DashboardView.vue"),
      },
      {
        path: "config",
        name: "admin-config",
        component: () => import("../views/admin/ConfigView.vue"),
      },
      {
        path: "rooms",
        name: "admin-rooms",
        component: () => import("../views/admin/RoomsView.vue"),
      },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach(async (to) => {
  const token = localStorage.getItem("token");

  if (to.meta.guestOnly && token) {
    try {
      const user = await getUserProfile();
      return (user?.role || "").toLowerCase() === "admin" ? { name: "admin-dashboard" } : { name: "home" };
    } catch {
      localStorage.removeItem("token");
      localStorage.removeItem("refresh_token");
      localStorage.removeItem("token_type");
      return true;
    }
  }

  if (to.meta.requiresAuth) {
    if (!token) {
      return { name: "login", query: { redirect: to.fullPath } };
    }
    try {
      const user = await getUserProfile();
      if (to.meta.requiresAdmin && (user?.role || "").toLowerCase() !== "admin") {
        return { name: "home" };
      }
    } catch {
      localStorage.removeItem("token");
      localStorage.removeItem("refresh_token");
      localStorage.removeItem("token_type");
      return { name: "login", query: { redirect: to.fullPath } };
    }
  }

  return true;
});

export default router;
