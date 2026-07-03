import { createRouter, createWebHistory } from 'vue-router'

import LandingView from './views/LandingView.vue'
import LoginView from './views/LoginView.vue'
import RegisterView from './views/RegisterView.vue'
import DashboardView from './views/DashboardView.vue'
import EditorView from './views/EditorView.vue'
import PublicView from './views/PublicView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'landing', component: LandingView },
    { path: '/login', name: 'login', component: LoginView },
    { path: '/register', name: 'register', component: RegisterView },
    { path: '/dashboard', name: 'dashboard', component: DashboardView, meta: { auth: true } },
    { path: '/editor/:id', name: 'editor', component: EditorView, meta: { auth: true } },
    { path: '/u/:slug', name: 'public', component: PublicView },
  ],
  scrollBehavior() {
    return { top: 0 }
  },
})

router.beforeEach((to) => {
  if (to.meta.auth && !localStorage.getItem('token')) {
    return { name: 'login', query: { next: to.fullPath } }
  }
})

export default router
