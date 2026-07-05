import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './app.css'

// Import views
import Home from './views/Home.vue'
import Chart from './views/Chart.vue'
import Compatibility from './views/Compatibility.vue'
import Agent from './views/Agent.vue'
import About from './views/About.vue'

// Router configuration
const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/chart', name: 'Chart', component: Chart },
  { path: '/compatibility', name: 'Compatibility', component: Compatibility },
  { path: '/agent', name: 'Agent', component: Agent },
  { path: '/about', name: 'About', component: About }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Create and mount the app
const app = createApp(App)
app.use(router)
app.mount('#app')