import { createRouter, createWebHistory } from 'vue-router'
import UserCenter from '@/views/UserCenter.vue'

const routes = [
  {
    path: '/',
    name: 'LoginEntry',
    component: () => import('@/views/LoginEntry.vue')
  },
  {
    path: '/home',
    name: 'Home',
    component: () => import('@/views/HomeView.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/user-center',
    name: 'UserCenter',
    component: UserCenter,
    meta: {
      requiresAuth: true // 需要登录才能访问
    }
  },
  {
    path: '/diary',
    name: 'DiaryCommunity',
    component: () => import('@/views/DiaryCommunity.vue')
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const userType = localStorage.getItem('userType')
  
  if (to.meta.requiresAuth && !userType) {
    // 如果需要认证但用户未登录，重定向到登录页
    next('/')
  } else {
    next()
  }
})

export default router