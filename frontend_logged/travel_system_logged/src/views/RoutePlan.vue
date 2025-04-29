<template>
  <div class="route-planner">
    <!-- 地图容器 -->
    <div id="map-container" class="map-container"></div>

    <!-- 优化后的控制面板 -->
    <div class="planner-panel">
      <div class="panel-header">
        <h2>北京邮电大学导航</h2>
        <div class="panel-toggle" @click="togglePanel">
          <span class="toggle-icon">▶</span>
        </div>
      </div>

      <div class="panel-content">
        <div class="search-group">
          <input 
            v-model="startLocation" 
            placeholder="输入起点（如：主楼）"
            class="search-input"
            @focus="showSearchResults = true"
          />
          <div v-if="showSearchResults" class="search-results">
            <div 
              v-for="(result, index) in searchResults" 
              :key="index"
              @click="selectResult(result)"
              class="result-item"
            >
              {{ result }}
            </div>
          </div>
        </div>

        <div class="route-info">
          <div class="route-stats">
            <div class="stat-item">
              <span class="stat-label">距离：</span>
              <span class="stat-value">{{ routeDistance }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">预计时间：</span>
              <span class="stat-value">{{ routeDuration }}</span>
            </div>
          </div>
          <button @click="calculateRoute" class="plan-btn">
            {{ isCalculating ? '重新规划' : '开始导航' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onBeforeUnmount } from 'vue'
import AMapLoader from '@amap/amap-jsapi-loader'

onMounted(async () => {
  try {
    // 正确挂载到全局对象
    window.AMap = await AMapLoader.load({
      key: '9ac93278af733b48f3c31aacb870082f',
      version: '2.0',
      plugins: ['AMap.ToolBar', 'AMap.Scale']
    })

    // 使用全局 AMap 实例
    new window.AMap.Map('map-container', {
      center: [116.3608, 39.9842],
      zoom: 16,
      viewMode: '2D',
      features: ['bg', 'road']
    })
  } catch (error) {
    console.error('地图加载失败:', error)
  }
})

onBeforeUnmount(() => {
  window.AMap?.destroy()
})
</script>

<style scoped>
#map-container {
  width: 100%;
  height: 100vh;
  touch-action: pan-y; /* 允许垂直滚动 */
}
</style>

<style scoped>
.route-planner {
  display: flex;
  height: 100vh; /* 确保容器高度 */
  overflow: hidden;
}

.map-container {
  flex: 1;
  height: 100%; /* 必须设置有效高度 */
  min-height: 600px; /* 最小高度保障 */
  border-radius: 10px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
}

.planner-panel {
  width: 350px;
  background: linear-gradient(to right, #f8f9fa, #e9ecef);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  padding: 15px;
  transition: width 0.3s ease;
  overflow-x: hidden; /* 移除滚动条 */
}

.panel-collapsed {
  width: 80px;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.panel-toggle {
  cursor: pointer;
  font-size: 1.2rem;
}

.search-group {
  position: relative;
  width:320px;
  margin-bottom: 20px;
}

.search-input {
  width: 100%;
  padding: 12px;
  border: 2px solid #e3e6f0;
  border-radius: 8px;
  font-size: 1rem;
  background: white;
}

.search-results {
  position: absolute;
  width: 100%;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  z-index: 1000;
  max-height: 200px;
  overflow-y: hidden; /* 移除滚动条 */
}

.result-item {
  padding: 12px;
  cursor: pointer;
  transition: background 0.2s;
}

.result-item:hover {
  background: #f1f5f9;
}

.route-info {
  margin-top: 20px;
  flex-grow: 1; /* 内容自适应填充 */
}

.route-stats {
  display: flex;
  justify-content: space-between;
  margin-bottom: 15px;
  padding: 10px;
  background: white;
  border-radius: 8px;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-label {
  color: #666;
  font-size: 0.9rem;
}

.stat-value {
  color: #333;
  font-weight: 500;
  font-size: 1.1rem;
}

.plan-btn {
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, #4a90e2, #63b3ed);
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 500;
  transition: transform 0.2s;
}

.plan-btn:hover {
  transform: translateY(-2px);
}

.info-window {
  background: white;
  padding: 10px;
  border-radius: 6px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.info-window h3 {
  margin: 0 0 8px 0;
  color: #333;
}

/* 路线动画 */
.polyline-animate {
  animation: pathDraw 2s ease-out forwards;
}

@keyframes pathDraw {
  from {
    stroke-dashoffset: 1000;
    opacity: 0;
  }
  to {
    stroke-dashoffset: 0;
    opacity: 1;
  }
}
</style>