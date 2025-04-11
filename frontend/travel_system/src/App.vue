<template>
  <div id="app">
    <!-- 优化后的导航栏 -->
    <el-header class="global-header">
      <div class="header-container">
        <!-- 图标与文字组合 -->
        <div class="header-title">
          <img 
            src="@/assets/logo.png" 
            alt="系统图标" 
            class="header-logo">
          <component :is="TravelIcon" class="header-icon" />
          <span class="header-text">旅行助手</span>
        </div>
        
        <!-- 可选的右侧操作区 -->
        <div class="header-actions">
          <!-- 示例：主题切换按钮 -->
          <el-button 
            type="text" 
            icon="el-icon-sun" 
            @click="toggleTheme"
          ></el-button>
        </div>
      </div>
    </el-header>

    <!-- 路由出口 -->
    <main class="main-wrapper">
      <router-view />
    </main>

    <!-- 页脚保持不变 -->
    <el-footer class="global-footer">
      <p>© 2025 旅行助手 版权所有 | 北京邮电大学 计算机学院（国家示范性软件学院）</p>
    </el-footer>
  </div>
</template>

<script setup>
import { ref } from 'vue'
// import { Travel } from '@element-plus/icons-vue'

const isDarkTheme = ref(false)

const toggleTheme = () => {
  isDarkTheme.value = !isDarkTheme.value
  document.documentElement.classList.toggle('dark', isDarkTheme.value)
}
</script>

<style scoped>
.global-header {
  padding: 0 2rem;
  background: linear-gradient(135deg, #3971db 0%, #032d56 100%);
  box-shadow: 0 4px 12px rgba(0,0,0,0.05);
  backdrop-filter: blur(8px);
  position: sticky;
  top: 0;
  z-index: 100;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-container {
  display: flex;
  align-items: center;
  width: 100%;
  gap: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.header-title {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-grow: 1;
}

.header-icon {
  width: 2.4rem;
  height: 2.4rem;
  color: var(--el-color-primary);
  filter: drop-shadow(0 2px 4px rgba(0,0,0,0.1));
  transition: transform 0.3s ease;
}

.header-text {
  font-family: 'Segoe UI Variable', 'PingFang SC', sans-serif;
  font-size: clamp(1.5rem, 4vw, 2rem);
  font-weight: 600;
  color: var(--el-text-color-primary);
  line-height: 1.2;
  white-space: nowrap;
  color:#f5f7fa
}

.header-title:hover .header-icon {
  transform: translateY(-2px);
}

.header-actions {
  display: flex;
  gap: 1.5rem;
}

.dark-mode .header-text {
  color: rgba(255,255,255,0.85);
}

.main-wrapper {
  min-height: calc(100vh - 160px);
  padding: 2rem;
}

.header-logo {
  width: 3.2rem;        /* 控制图片宽度 */
  height: 3.2rem;       /* 保持宽高比 */
  margin-right: 1rem;   /* 与文字间距 */
  filter: brightness(0.8); /* 调整亮度 */
}

/* 悬停效果 */
.header-title:hover .header-logo {
  filter: brightness(1.2);
  transform: scale(1.05);
}

/* 响应式调整 */
@media (max-width: 768px) {
  .header-container {
    gap: 1rem;
    padding: 0 1rem;
  }

  .header-text {
    font-size: 1.2rem;
  }
}

.global-footer {
  background: #f5f7fa;
  padding: 1rem;
  text-align: center; /* 新增居中属性 */
}

.global-footer p {
  margin: 0; /* 去除默认外边距 */
  font-size: 0.9rem;
  color: #343434;
  line-height: 1.5;
}

</style>