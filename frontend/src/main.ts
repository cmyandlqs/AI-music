import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import pinia from './stores'
import routes from './router/routes'
import './assets/styles/main.css'

const router = createRouter({
  history: createWebHistory(),
  routes
})

const app = createApp(App)

app.use(pinia)
app.use(router)

app.mount('#app')
