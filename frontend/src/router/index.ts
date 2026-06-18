import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router';

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/HwHome.vue'),
  },
  {
    path: '/category',
    name: 'category',
    component: () => import('../views/HwCategory.vue'),
  },
  {
    path: '/find',
    name: 'find',
    component: () => import('../views/HwFind.vue'),
  },
  {
    path: '/cart',
    name: 'cart',
    component: () => import('../views/HwCart.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/profile',
    name: 'profile',
    component: () => import('../views/HwProfile.vue'),
  },
  {
    path: '/product/:id',
    name: 'product',
    component: () => import('../views/ProductDetail.vue'),
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('../views/Login.vue'),
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('../views/Register.vue'),
  },
  {
    path: '/order/:id',
    name: 'order',
    component: () => import('../views/OrderDetail.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/checkout',
    name: 'checkout',
    component: () => import('../views/Checkout.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/favorites',
    name: 'favorites',
    component: () => import('../views/Favorites.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/coupons',
    name: 'coupons',
    component: () => import('../views/Coupons.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/address',
    name: 'address',
    component: () => import('../views/Address.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/member',
    name: 'member',
    component: () => import('../views/Member.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/help',
    name: 'help',
    component: () => import('../views/Help.vue'),
  },
  {
    path: '/settings',
    name: 'settings',
    component: () => import('../views/Settings.vue'),
    meta: { requiresAuth: true },
  },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token');
  if (to.meta.requiresAuth && !token) {
    next({ path: '/login', query: { redirect: to.fullPath } });
  } else {
    next();
  }
});

export default router;
