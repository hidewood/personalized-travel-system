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
    meta: { requiresAuth: true },
    allowedRoles: ['user', 'guest']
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
  },
  {
    path: '/diary/detail/:id',
    name: 'DiaryDetail',
    component: () => import('@/views/DiaryDetail.vue'),
    props: true
  },
  {
    path: '/search',
    name: 'PlaceSearch',
    component: () => import('@/views/PlaceSearch.vue'),
    props: (route) => ({ query: route.query.q })
  },
  {
    path: '/place/:id',
    name: 'PlaceDetail',
    component: () => import('@/views/PlaceDetail.vue'),
    props: true
  },
  {
    path: '/recommend',
    name: 'RecommendAdvise',
    component: () => import('@/views/RecommendAdvise.vue'),
    props: (route) => ({ query: route.query.q })
  },
  {
    path: '/route',
    name: 'RoutePlan',
    component: () => import('@/views/RoutePlan.vue'),
  },
  {
    path: '/flight',
    name: 'FlightBooking',
    component: () => import('@/views/FlightBooking.vue'),
  },
  {
    path: '/location/:id',
    name: 'LocationDetail',
    component: () => import('@/views/LocationDetail.vue'),
    props: true,
    meta: {
      title: '景点详情'
    }
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

// 路由守卫
// router.beforeEach((to, from, next) => {
//   const userType = localStorage.getItem('userType')
//   const token = localStorage.getItem('authToken')

//   if (to.meta.requiresAuth && (!userType || !token)) {
//     // 如果需要认证但用户未登录，重定向到登录页
//     next('/')
//   } else {
//     next()
//   }
// })
router.beforeEach((to, from, next) => {
  const userType = localStorage.getItem('userType')
  const token = localStorage.getItem('authToken')

  if (to.meta.requiresAuth) {
    if (!userType || (!token && userType !== 'guest')) {
      return next('/')
    }

    if (to.meta.allowedRoles && !to.meta.allowedRoles.includes(userType)) {
      return next('/403')
    }
  }

  next()
})

export default router