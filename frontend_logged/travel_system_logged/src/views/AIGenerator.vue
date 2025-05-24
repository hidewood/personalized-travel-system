<template>
  <div class="ai-generator">
    <!-- 页面头部 -->
    <div class="page-header">
      <div class="header-content">
        <h1 class="page-title">
          <i class="el-icon-magic-stick"></i>
          AI智能生成中心
        </h1>
        <p class="page-subtitle">
          利用人工智能技术，为您提供个性化的旅游内容生成服务
        </p>
      </div>
    </div>

    <!-- 功能导航卡片 -->
    <div class="function-cards">
      <div class="container">
        <div class="cards-grid">
          <!-- 旅游计划生成 -->
          <div
            class="function-card"
            :class="{ active: activeTab === 'travel-plan' }"
            @click="setActiveTab('travel-plan')"
          >
            <div class="card-icon">
              <i class="el-icon-map-location"></i>
            </div>
            <h3>智能旅游计划</h3>
            <p>基于您的偏好和目的地，生成详细的旅游行程安排</p>
          </div>

          <!-- 文章摘要生成 -->
          <div
            class="function-card"
            :class="{ active: activeTab === 'article-summary' }"
            @click="setActiveTab('article-summary')"
          >
            <div class="card-icon">
              <i class="el-icon-document"></i>
            </div>
            <h3>文章摘要生成</h3>
            <p>为旅游文章自动生成简洁准确的摘要</p>
          </div>

          <!-- 地点描述生成 -->
          <div
            class="function-card"
            :class="{ active: activeTab === 'location-description' }"
            @click="setActiveTab('location-description')"
          >
            <div class="card-icon">
              <i class="el-icon-place"></i>
            </div>
            <h3>地点描述生成</h3>
            <p>为景点生成详细生动的描述文本</p>
          </div>



          <!-- 场景描述生成 -->
          <div
            class="function-card"
            :class="{ active: activeTab === 'scene-description' }"
            @click="setActiveTab('scene-description')"
          >
            <div class="card-icon">
              <i class="el-icon-camera"></i>
            </div>
            <h3>场景描述生成</h3>
            <p>根据提示词或图片生成详细的场景描述</p>
          </div>

          <!-- AI图片生成 -->
          <div
            class="function-card"
            :class="{ active: activeTab === 'image-generation' }"
            @click="setActiveTab('image-generation')"
          >
            <div class="card-icon">
              <i class="el-icon-picture"></i>
            </div>
            <h3>AI图片生成</h3>
            <p>基于腾讯混元大模型，根据文字描述生成精美图片</p>
          </div>

        </div>
      </div>
    </div>

    <!-- 功能内容区域 -->
    <div class="content-area">
      <div class="container">
        <!-- 旅游计划生成 -->
        <div v-if="activeTab === 'travel-plan'" class="content-panel">
          <TravelPlanGenerator @generated="handleGenerated" />
        </div>

        <!-- 文章摘要生成 -->
        <div v-if="activeTab === 'article-summary'" class="content-panel">
          <ArticleSummaryGenerator @generated="handleGenerated" />
        </div>

        <!-- 地点描述生成 -->
        <div v-if="activeTab === 'location-description'" class="content-panel">
          <LocationDescriptionGenerator @generated="handleGenerated" />
        </div>



        <!-- 场景描述生成 -->
        <div v-if="activeTab === 'scene-description'" class="content-panel">
          <SceneDescriptionGenerator @generated="handleGenerated" />
        </div>

        <!-- AI图片生成 -->
        <div v-if="activeTab === 'image-generation'" class="content-panel">
          <ImageGenerator @generated="handleGenerated" />
        </div>

      </div>
    </div>

    <!-- 生成历史 -->
    <div class="history-section" v-if="generationHistory.length > 0">
      <div class="container">
        <h2>生成历史</h2>
        <div class="history-list">
          <div
            v-for="(item, index) in generationHistory"
            :key="index"
            class="history-item"
          >
            <div class="history-header">
              <span class="history-type">{{ getHistoryTypeLabel(item.type) }}</span>
              <span class="history-time">{{ formatTime(item.timestamp) }}</span>
            </div>
            <div class="history-content">
              {{ item.content.substring(0, 200) }}...
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import TravelPlanGenerator from '@/components/ai/TravelPlanGenerator.vue'
import ArticleSummaryGenerator from '@/components/ai/ArticleSummaryGenerator.vue'
import LocationDescriptionGenerator from '@/components/ai/LocationDescriptionGenerator.vue'
import SceneDescriptionGenerator from '@/components/ai/SceneDescriptionGenerator.vue'
import ImageGenerator from '@/components/ai/ImageGenerator.vue'



export default {
  name: 'AIGenerator',
  components: {
    TravelPlanGenerator,
    ArticleSummaryGenerator,
    LocationDescriptionGenerator,
    SceneDescriptionGenerator,
    ImageGenerator
  },
  setup() {
    const activeTab = ref('travel-plan')
    const generationHistory = ref([])

    // 设置活动标签
    const setActiveTab = (tab) => {
      activeTab.value = tab
    }

    // 处理生成结果
    const handleGenerated = (result) => {
      // 添加到历史记录
      generationHistory.value.unshift({
        type: activeTab.value,
        content: typeof result === 'string' ? result : JSON.stringify(result),
        timestamp: new Date()
      })

      // 限制历史记录数量
      if (generationHistory.value.length > 10) {
        generationHistory.value = generationHistory.value.slice(0, 10)
      }

      // 保存到本地存储
      localStorage.setItem('ai_generation_history', JSON.stringify(generationHistory.value))

      ElMessage.success('内容生成成功！')
    }

    // 获取历史类型标签
    const getHistoryTypeLabel = (type) => {
      const labels = {
        'travel-plan': '旅游计划',
        'article-summary': '文章摘要',
        'location-description': '地点描述',
        'scene-description': '场景描述',
        'image-generation': 'AI图片生成'
      }
      return labels[type] || type
    }

    // 格式化时间
    const formatTime = (timestamp) => {
      const date = new Date(timestamp)
      return date.toLocaleString('zh-CN')
    }

    // 加载历史记录
    const loadHistory = () => {
      try {
        const saved = localStorage.getItem('ai_generation_history')
        if (saved) {
          generationHistory.value = JSON.parse(saved)
        }
      } catch (error) {
        console.error('加载历史记录失败:', error)
      }
    }

    onMounted(() => {
      loadHistory()
    })

    return {
      activeTab,
      generationHistory,
      setActiveTab,
      handleGenerated,
      getHistoryTypeLabel,
      formatTime
    }
  }
}
</script>

<style scoped>
.ai-generator {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.page-header {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  padding: 60px 0;
  text-align: center;
  color: white;
}

.header-content {
  max-width: 800px;
  margin: 0 auto;
  padding: 0 20px;
}

.page-title {
  font-size: 3rem;
  font-weight: 700;
  margin-bottom: 20px;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}

.page-title i {
  margin-right: 15px;
  color: #ffd700;
}

.page-subtitle {
  font-size: 1.2rem;
  opacity: 0.9;
  line-height: 1.6;
}

.function-cards {
  padding: 80px 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.function-card {
  background: white;
  border-radius: 20px;
  padding: 40px 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  border: 3px solid transparent;
}

.function-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
}

.function-card.active {
  border-color: #667eea;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.card-icon {
  width: 80px;
  height: 80px;
  margin: 0 auto 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
  color: white;
}

.function-card.active .card-icon {
  background: rgba(255, 255, 255, 0.2);
}

.function-card h3 {
  font-size: 1.5rem;
  font-weight: 600;
  margin-bottom: 15px;
}

.function-card p {
  color: #666;
  line-height: 1.6;
}

.function-card.active p {
  color: rgba(255, 255, 255, 0.9);
}

.content-area {
  background: white;
  min-height: 600px;
  padding: 60px 0;
}

.content-panel {
  background: white;
  border-radius: 20px;
  padding: 40px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

.history-section {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  padding: 60px 0;
  color: white;
}

.history-section h2 {
  text-align: center;
  margin-bottom: 40px;
  font-size: 2rem;
  font-weight: 600;
}

.history-list {
  display: grid;
  gap: 20px;
}

.history-item {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 15px;
  padding: 25px;
  backdrop-filter: blur(5px);
}

.history-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.history-type {
  background: #ffd700;
  color: #333;
  padding: 5px 15px;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 600;
}

.history-time {
  opacity: 0.8;
  font-size: 0.9rem;
}

.history-content {
  line-height: 1.6;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .page-title {
    font-size: 2rem;
  }

  .cards-grid {
    grid-template-columns: 1fr;
  }

  .function-card {
    padding: 30px 20px;
  }

  .content-panel {
    padding: 30px 20px;
  }
}
</style>
