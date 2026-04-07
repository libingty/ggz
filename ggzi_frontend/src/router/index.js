import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'

const routes = [
  {
    path: '/',
    name: 'Login',
    component: Login
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue')
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    children: [
      {
        path: 'employees',
        name: 'Employees',
        component: () => import('../views/Employees.vue')
      },
      {
        path: 'salary-structures',
        name: 'SalaryStructures',
        component: () => import('../views/SalaryStructures.vue')
      },
      {
        path: 'salary-calculations',
        name: 'SalaryCalculations',
        component: () => import('../views/SalaryCalculations.vue')
      },
      {
        path: 'attendances',
        name: 'Attendances',
        component: () => import('../views/Attendances.vue')
      },
      {
        path: 'performances',
        name: 'Performances',
        component: () => import('../views/Performances.vue')
      },
      {
        path: 'salary-slips',
        name: 'SalarySlips',
        component: () => import('../views/SalarySlips.vue')
      },
      {
        path: 'stats',
        name: 'Stats',
        component: () => import('../views/Stats.vue')
      }
    ]
  },
  {
    path: '/admin',
    name: 'Admin',
    component: () => import('../views/Admin.vue'),
    children: [
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('../views/admin/Dashboard.vue')
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('../views/admin/Users.vue')
      },
      {
        path: 'employees',
        name: 'AdminEmployees',
        component: () => import('../views/Employees.vue')
      },
      {
        path: 'salary-structures',
        name: 'AdminSalaryStructures',
        component: () => import('../views/SalaryStructures.vue')
      },
      {
        path: 'salary-calculations',
        name: 'AdminSalaryCalculations',
        component: () => import('../views/SalaryCalculations.vue')
      },
      {
        path: 'attendances',
        name: 'AdminAttendances',
        component: () => import('../views/Attendances.vue')
      },
      {
        path: 'performances',
        name: 'AdminPerformances',
        component: () => import('../views/Performances.vue')
      },
      {
        path: 'salary-slips',
        name: 'AdminSalarySlips',
        component: () => import('../views/SalarySlips.vue')
      },
      {
        path: 'settings',
        name: 'AdminSettings',
        component: () => import('../views/admin/Settings.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  if (to.path !== '/' && to.path !== '/register' && !token) {
    next('/')
  } else {
    next()
  }
})

export default router
