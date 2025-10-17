import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './style.css'

// 导入页面组件
import Home from './views/Home.vue'
import Graduate from './views/Graduate.vue'
import Research from './views/Research.vue'
import Undergraduate from './views/Undergraduate.vue'
import StudentActivities from './views/StudentActivities.vue'

// 路由配置
const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/graduate', name: 'Graduate', component: Graduate },
  { path: '/research', name: 'Research', component: Research },
  { path: '/undergraduate', name: 'Undergraduate', component: Undergraduate },
  { path: '/student-activities', name: 'StudentActivities', component: StudentActivities }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守护
router.beforeEach((to, from, next) => {
  // 这里可以添加路由守护逻辑
  // 例如：权限检查、登录状态验证等
  console.log(`导航到: ${to.path}`)
  next()
})

const app = createApp(App)
app.use(router)
app.mount('#app')