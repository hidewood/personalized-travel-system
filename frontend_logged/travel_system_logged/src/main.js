import { createApp } from 'vue'
import App from './App.vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import router from './router'
import store from './store' // 导入Vuex store
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import 'process/browser'
import './shims/resize-observer'
window.process = { env: { NODE_ENV: 'development' } } // 添加环境变量模拟

import { Plus, Message, Star } from '@element-plus/icons-vue'

const app = createApp(App)

// 全局注册Element Plus图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

app.component(Plus.name, Plus)
app.component(Message.name, Message)
app.component(Star.name, Star)

app.use(ElementPlus)
app.use(router)
app.use(store) // 使用Vuex store
app.mount('#app')