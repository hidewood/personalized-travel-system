<template>
  <div class="simplified-aigc-generator">
    <!-- 头部介绍 -->
    <div class="aigc-header">
      <h2>🎬 AIGC动画生成器</h2>
      <p>使用AI技术为您的旅游日记生成动画风格的视觉体验</p>

      <!-- 功能特色 -->
      <div class="feature-showcase">
        <div class="feature-item">
          <span class="feature-icon">🎨</span>
          <span class="feature-text">豆包文生图</span>
        </div>
        <div class="feature-item">
          <span class="feature-icon">🎬</span>
          <span class="feature-text">豆包文生视频</span>
        </div>
        <div class="feature-item">
          <span class="feature-icon">🖼️</span>
          <span class="feature-text">豆包图生视频</span>
        </div>
        <div class="feature-item">
          <span class="feature-icon">🎵</span>
          <span class="feature-text">智能配乐</span>
        </div>
      </div>
    </div>

    <!-- 生成表单 -->
    <div class="generation-form">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="120px">
        <!-- 选择日记 -->
        <el-form-item label="选择日记" prop="articleId" required>
          <el-select
            v-model="form.articleId"
            placeholder="请选择要生成AIGC动画的旅游日记"
            style="width: 100%;"
            @change="handleArticleChange"
          >
            <el-option
              v-for="article in articles"
              :key="article.article_id"
              :label="article.title"
              :value="article.article_id"
            >
              <div class="article-option">
                <div class="article-title">{{ article.title }}</div>
                <div class="article-meta">
                  {{ formatDate(article.created_at) }} · {{ article.content?.length || 0 }}字
                </div>
              </div>
            </el-option>
          </el-select>
        </el-form-item>

        <!-- 动画风格 -->
        <el-form-item label="动画风格" prop="animationStyle">
          <el-radio-group v-model="form.animationStyle">
            <el-radio-button label="温馨">🌸 温馨</el-radio-button>
            <el-radio-button label="活泼">🎉 活泼</el-radio-button>
            <el-radio-button label="文艺">🎨 文艺</el-radio-button>
            <el-radio-button label="震撼">⚡ 震撼</el-radio-button>
            <el-radio-button label="怀旧">📸 怀旧</el-radio-button>
          </el-radio-group>
        </el-form-item>

        <!-- 动画时长 -->
        <el-form-item label="动画时长" prop="duration">
          <el-radio-group v-model="form.duration">
            <el-radio-button label="短">📱 短片 (30-60秒)</el-radio-button>
            <el-radio-button label="中等">🎬 中等 (1-2分钟)</el-radio-button>
            <el-radio-button label="长">📺 长片 (2-3分钟)</el-radio-button>
          </el-radio-group>
        </el-form-item>

        <!-- 重点元素 -->
        <el-form-item label="重点元素" prop="focusElements">
          <el-checkbox-group v-model="form.focusElements">
            <el-checkbox label="风景">🏞️ 风景</el-checkbox>
            <el-checkbox label="建筑">🏛️ 建筑</el-checkbox>
            <el-checkbox label="人物">👥 人物</el-checkbox>
            <el-checkbox label="美食">🍜 美食</el-checkbox>
            <el-checkbox label="文化">🎭 文化</el-checkbox>
            <el-checkbox label="情感">💝 情感</el-checkbox>
          </el-checkbox-group>
        </el-form-item>

        <!-- 背景音乐 -->
        <el-form-item label="背景音乐">
          <el-select
            v-model="form.backgroundMusic"
            placeholder="选择背景音乐（可选）"
            clearable
            style="width: 100%;"
          >
            <el-option
              v-for="music in availableMusic"
              :key="music.filename"
              :label="music.name"
              :value="music.filename"
            >
              <div class="music-option">
                <span>{{ music.name }}</span>
                <span class="music-duration">{{ formatDuration(music.duration) }}</span>
              </div>
            </el-option>
          </el-select>
          <div class="form-tip">
            系统会根据视频时长智能截取或循环播放音乐
          </div>
        </el-form-item>

        <!-- 生成按钮 -->
        <el-form-item>
          <el-button
            type="primary"
            @click="generateAIGC"
            :loading="loading"
            size="large"
            class="generate-btn"
          >
            <span v-if="!loading">🎬 生成AIGC动画</span>
            <span v-else>{{ loadingText }}</span>
          </el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 生成结果 -->
    <div v-if="result" class="result-section">
      <h3>🎉 生成结果</h3>

      <!-- 主视频 -->
      <div v-if="result.animation?.main_video" class="main-video">
        <div v-if="result.animation.main_video.status === 'completed'">
          <video
            :src="result.animation.main_video.url"
            controls
            class="result-video"
          >
            您的浏览器不支持视频播放
          </video>
        </div>
        <div v-else-if="result.animation.main_video.status === 'processing'" class="processing-state">
          <el-icon class="is-loading"><Loading /></el-icon>
          <p>AI正在生成您的专属动画...</p>
          <p>预计需要1-3分钟，请耐心等待</p>
        </div>
      </div>

      <!-- AI生成的媒体 -->
      <div v-if="result.generated_media" class="generated-media">
        <!-- 生成的图片 -->
        <div v-if="result.generated_media.images?.length" class="ai-images">
          <h4>🎨 AI生成图片</h4>
          <div class="images-grid">
            <div
              v-for="image in result.generated_media.images"
              :key="image.scene_id"
              class="image-item"
            >
              <img :src="image.url" :alt="image.scene_title" />
              <div class="image-info">
                <span class="scene-title">{{ image.scene_title }}</span>
                <span class="image-type">{{ image.platform }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 生成的视频 -->
        <div v-if="result.generated_media.videos?.length" class="ai-videos">
          <div class="videos-header">
            <h4>🎬 AI生成视频</h4>
            <el-button
              @click="refreshVideoStatus"
              size="small"
              type="primary"
              :loading="refreshingVideos"
            >
              <el-icon><Refresh /></el-icon>
              刷新状态
            </el-button>
          </div>
          <div class="videos-grid">
            <div
              v-for="video in result.generated_media.videos"
              :key="video.scene_id"
              class="video-item"
            >
              <div v-if="video.status === 'completed'">
                <video :src="video.url" controls class="ai-video">
                  您的浏览器不支持视频播放
                </video>
              </div>
              <div v-else class="video-processing">
                <el-icon class="is-loading"><Loading /></el-icon>
                <p>{{ video.scene_title }} 生成中...</p>
                <div v-if="video.progress" class="progress-info">
                  <el-progress :percentage="video.progress" :show-text="true" />
                  <p class="progress-text">进度: {{ video.progress }}%</p>
                </div>
                <div v-else class="progress-info">
                  <el-progress :percentage="0" :show-text="false" status="active" />
                  <p class="progress-text">正在处理中，请耐心等待...</p>
                </div>
              </div>
              <div class="video-info">
                <span class="scene-title">{{ video.scene_title }}</span>
                <span class="video-status" :class="getStatusClass(video.status)">
                  {{ getStatusText(video.status) }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="result-actions">
        <el-button @click="downloadResult" type="primary">
          <el-icon><Download /></el-icon>
          下载结果
        </el-button>
        <el-button @click="shareResult" type="success">
          <el-icon><Share /></el-icon>
          分享动画
        </el-button>
        <el-button @click="regenerate" type="warning">
          <el-icon><Refresh /></el-icon>
          重新生成
        </el-button>
      </div>
    </div>

    <!-- 错误提示 -->
    <div v-if="error" class="error-section">
      <el-alert
        :title="error"
        type="error"
        :closable="false"
        show-icon
      />
    </div>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Loading, Download, Share, Refresh } from '@element-plus/icons-vue'
import axios from 'axios'

export default {
  name: 'SimplifiedAIGCGenerator',
  components: {
    Loading,
    Download,
    Share,
    Refresh
  },
  setup() {
    const formRef = ref()
    const loading = ref(false)
    const loadingText = ref('生成中...')
    const result = ref(null)
    const error = ref('')
    const articles = ref([])
    const availableMusic = ref([])
    const refreshingVideos = ref(false)

    const form = reactive({
      articleId: null,
      animationStyle: '温馨',
      duration: '中等',
      focusElements: ['风景', '情感'],
      backgroundMusic: null
    })

    const rules = {
      articleId: [
        { required: true, message: '请选择日记', trigger: 'change' }
      ]
    }

    // 获取文章列表
    const fetchArticles = async () => {
      try {
        console.log('🔍 开始获取文章列表...')
        const response = await axios.get('http://localhost:5000/api/articles')
        console.log('📡 文章API响应:', response.data)

        if (response.data.code === 0) {
          articles.value = response.data.data.articles || []
          console.log('✅ 成功获取文章列表:', articles.value.length, '篇文章')
          console.log('📝 文章数据:', articles.value)
        } else {
          console.error('❌ 文章API返回错误:', response.data.message)
        }
      } catch (err) {
        console.error('❌ 获取文章列表失败:', err)
        ElMessage.error('获取文章列表失败，请检查网络连接')
      }
    }

    // 获取音乐列表
    const fetchMusic = async () => {
      try {
        console.log('🎵 开始获取音乐列表...')
        const response = await axios.get('http://localhost:5000/api/music')
        console.log('📡 音乐API响应:', response.data)

        if (response.data.code === 0) {
          availableMusic.value = response.data.data || []
          console.log('✅ 成功获取音乐列表:', availableMusic.value.length, '首音乐')
          console.log('🎵 音乐数据:', availableMusic.value)
        } else {
          console.error('❌ 音乐API返回错误:', response.data.message)
        }
      } catch (err) {
        console.error('❌ 获取音乐列表失败:', err)
        ElMessage.error('获取音乐列表失败，请检查网络连接')
      }
    }

    // 生成AIGC动画
    const generateAIGC = async () => {
      try {
        await formRef.value.validate()

        loading.value = true
        error.value = ''
        result.value = null
        loadingText.value = 'AI正在分析日记内容...'

        const response = await axios.post('http://localhost:5000/api/ai/generate_unified_aigc', {
          article_id: form.articleId,
          animation_style: form.animationStyle,
          duration: form.duration,
          focus_elements: form.focusElements.join(', '),
          background_music: form.backgroundMusic
        })

        if (response.data.code === 0) {
          result.value = response.data.data
          ElMessage.success('🎨 AIGC动画生成成功！')

          // 开始轮询检查视频状态
          startVideoStatusPolling()
        } else {
          error.value = response.data.message || '生成失败'
          ElMessage.error(error.value)
        }
      } catch (err) {
        console.error('AIGC生成失败:', err)
        error.value = `生成失败: ${err.message}`
        ElMessage.error('生成失败，请检查网络连接')
      } finally {
        loading.value = false
        loadingText.value = '生成中...'
      }
    }

    // 其他方法
    const handleArticleChange = () => {
      // 文章选择变化处理
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString()
    }

    const formatDuration = (duration) => {
      const minutes = Math.floor(duration / 60)
      const seconds = duration % 60
      return `${minutes}:${seconds.toString().padStart(2, '0')}`
    }

    const downloadResult = () => {
      ElMessage.info('下载功能开发中...')
    }

    const shareResult = () => {
      ElMessage.info('分享功能开发中...')
    }

    const regenerate = () => {
      result.value = null
      error.value = ''
    }

    // 视频状态轮询
    const startVideoStatusPolling = () => {
      if (!result.value?.generated_media?.videos) return

      console.log('🔄 开始轮询视频状态...')

      const videos = result.value.generated_media.videos
      const processingVideos = videos.filter(video => video.status === 'processing' && video.task_id)

      if (processingVideos.length === 0) {
        console.log('✅ 没有需要轮询的视频')
        return
      }

      console.log(`🎬 开始轮询 ${processingVideos.length} 个视频任务`)

      processingVideos.forEach(video => {
        pollVideoStatus(video.task_id, video.scene_id)
      })
    }

    const pollVideoStatus = async (taskId, sceneId) => {
      const maxAttempts = 30 // 最多轮询30次（5分钟）
      let attempts = 0

      const poll = async () => {
        try {
          attempts++
          console.log(`🔍 轮询视频状态 ${taskId} (第${attempts}次)`)

          const response = await axios.get(`http://localhost:5000/api/ai/check_video_status/${taskId}`)

          if (response.data.code === 0) {
            const statusData = response.data.data
            console.log(`📡 视频状态响应:`, statusData)

            // 更新结果中的视频状态
            if (result.value?.generated_media?.videos) {
              const videoIndex = result.value.generated_media.videos.findIndex(v => v.task_id === taskId)
              if (videoIndex !== -1) {
                result.value.generated_media.videos[videoIndex].status = statusData.status
                if (statusData.url) {
                  result.value.generated_media.videos[videoIndex].url = statusData.url
                }
                if (statusData.progress) {
                  result.value.generated_media.videos[videoIndex].progress = statusData.progress
                }
              }
            }

            if (statusData.status === 'completed') {
              console.log(`✅ 视频 ${taskId} 生成完成`)
              ElMessage.success(`🎬 场景${sceneId}视频生成完成！`)
              return // 停止轮询
            } else if (statusData.status === 'failed') {
              console.log(`❌ 视频 ${taskId} 生成失败`)
              ElMessage.error(`❌ 场景${sceneId}视频生成失败`)
              return // 停止轮询
            } else if (statusData.status === 'processing') {
              console.log(`⏳ 视频 ${taskId} 仍在生成中...`)

              // 继续轮询
              if (attempts < maxAttempts) {
                setTimeout(poll, 10000) // 10秒后再次检查
              } else {
                console.log(`⏰ 视频 ${taskId} 轮询超时`)
                ElMessage.warning(`⏰ 场景${sceneId}视频生成超时，请稍后手动刷新`)
              }
            }
          } else {
            console.error(`❌ 检查视频状态失败:`, response.data.message)
            if (attempts < maxAttempts) {
              setTimeout(poll, 10000) // 10秒后重试
            }
          }
        } catch (err) {
          console.error(`❌ 轮询视频状态异常:`, err)
          if (attempts < maxAttempts) {
            setTimeout(poll, 10000) // 10秒后重试
          }
        }
      }

      // 开始轮询
      poll()
    }

    // 手动刷新视频状态
    const refreshVideoStatus = async () => {
      if (!result.value?.generated_media?.videos) return

      refreshingVideos.value = true
      console.log('🔄 手动刷新视频状态...')

      try {
        const videos = result.value.generated_media.videos
        const processingVideos = videos.filter(video =>
          (video.status === 'processing' || video.status === 'pending') && video.task_id
        )

        if (processingVideos.length === 0) {
          ElMessage.info('没有需要刷新的视频任务')
          return
        }

        console.log(`🎬 刷新 ${processingVideos.length} 个视频任务状态`)

        // 并行检查所有视频状态
        const statusPromises = processingVideos.map(async (video) => {
          try {
            const response = await axios.get(`http://localhost:5000/api/ai/check_video_status/${video.task_id}`)

            if (response.data.code === 0) {
              const statusData = response.data.data
              console.log(`📡 视频 ${video.task_id} 状态:`, statusData)

              // 更新视频状态
              const videoIndex = result.value.generated_media.videos.findIndex(v => v.task_id === video.task_id)
              if (videoIndex !== -1) {
                result.value.generated_media.videos[videoIndex].status = statusData.status
                if (statusData.url) {
                  result.value.generated_media.videos[videoIndex].url = statusData.url
                }
                if (statusData.progress !== undefined) {
                  result.value.generated_media.videos[videoIndex].progress = statusData.progress
                }
              }

              return {
                task_id: video.task_id,
                scene_id: video.scene_id,
                status: statusData.status,
                url: statusData.url
              }
            }
          } catch (err) {
            console.error(`❌ 检查视频 ${video.task_id} 状态失败:`, err)
            return {
              task_id: video.task_id,
              scene_id: video.scene_id,
              status: 'error',
              error: err.message
            }
          }
        })

        const results = await Promise.all(statusPromises)

        // 统计结果
        const completedCount = results.filter(r => r.status === 'completed').length
        const processingCount = results.filter(r => r.status === 'processing').length
        const failedCount = results.filter(r => r.status === 'failed' || r.status === 'error').length

        let message = '视频状态已刷新'
        if (completedCount > 0) {
          message += `，${completedCount}个已完成`
        }
        if (processingCount > 0) {
          message += `，${processingCount}个处理中`
        }
        if (failedCount > 0) {
          message += `，${failedCount}个失败`
        }

        ElMessage.success(message)

        // 如果有完成的视频，显示通知
        results.forEach(result => {
          if (result.status === 'completed') {
            ElMessage.success(`🎬 场景${result.scene_id}视频生成完成！`)
          } else if (result.status === 'failed') {
            ElMessage.error(`❌ 场景${result.scene_id}视频生成失败`)
          }
        })

      } catch (err) {
        console.error('❌ 刷新视频状态失败:', err)
        ElMessage.error('刷新视频状态失败，请检查网络连接')
      } finally {
        refreshingVideos.value = false
      }
    }

    // 获取状态样式类
    const getStatusClass = (status) => {
      switch (status) {
        case 'completed':
          return 'status-completed'
        case 'processing':
          return 'status-processing'
        case 'failed':
          return 'status-failed'
        default:
          return 'status-unknown'
      }
    }

    // 获取状态文本
    const getStatusText = (status) => {
      switch (status) {
        case 'completed':
          return '✅ 已完成'
        case 'processing':
          return '⏳ 生成中'
        case 'failed':
          return '❌ 失败'
        case 'pending':
          return '⏸️ 等待中'
        default:
          return '❓ 未知'
      }
    }

    onMounted(() => {
      fetchArticles()
      fetchMusic()
    })

    return {
      formRef,
      form,
      rules,
      loading,
      loadingText,
      result,
      error,
      articles,
      availableMusic,
      refreshingVideos,
      generateAIGC,
      handleArticleChange,
      formatDate,
      formatDuration,
      downloadResult,
      shareResult,
      regenerate,
      startVideoStatusPolling,
      pollVideoStatus,
      refreshVideoStatus,
      getStatusClass,
      getStatusText
    }
  }
}
</script>

<style scoped>
.simplified-aigc-generator {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

/* 头部样式 */
.aigc-header {
  text-align: center;
  margin-bottom: 30px;
  padding: 30px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 15px;
  color: white;
}

.aigc-header h2 {
  margin: 0 0 10px 0;
  font-size: 2rem;
  font-weight: 600;
}

.aigc-header p {
  margin: 0 0 20px 0;
  opacity: 0.9;
  font-size: 1.1rem;
}

.feature-showcase {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 15px;
  margin-top: 20px;
}

.feature-item {
  background: rgba(255, 255, 255, 0.1);
  padding: 15px;
  border-radius: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  backdrop-filter: blur(10px);
}

.feature-icon {
  font-size: 1.5rem;
}

.feature-text {
  font-size: 0.9rem;
  font-weight: 500;
}

/* 表单样式 */
.generation-form {
  background: white;
  padding: 30px;
  border-radius: 15px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  margin-bottom: 30px;
}

.article-option {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.article-title {
  font-weight: 500;
  color: #333;
}

.article-meta {
  font-size: 12px;
  color: #8492a6;
}

.music-option {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.music-duration {
  color: #409EFF;
  font-size: 12px;
  font-weight: bold;
}

.form-tip {
  margin-top: 5px;
  font-size: 12px;
  color: #8492a6;
}

.generate-btn {
  width: 200px;
  height: 50px;
  font-size: 16px;
  font-weight: 600;
}

/* 结果样式 */
.result-section {
  background: white;
  padding: 30px;
  border-radius: 15px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  margin-bottom: 30px;
}

.result-section h3 {
  margin: 0 0 20px 0;
  color: #333;
  font-size: 1.5rem;
}

.main-video {
  margin-bottom: 30px;
}

.result-video {
  width: 100%;
  max-width: 800px;
  border-radius: 10px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.processing-state {
  text-align: center;
  padding: 40px;
  background: #f8f9fa;
  border-radius: 10px;
}

.processing-state p {
  margin: 10px 0;
  color: #666;
}

/* 生成媒体样式 */
.generated-media {
  margin-bottom: 30px;
}

.ai-images h4,
.ai-videos h4 {
  margin: 0 0 15px 0;
  color: #333;
  font-size: 1.2rem;
}

.videos-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.videos-header h4 {
  margin: 0;
}

.images-grid,
.videos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.image-item,
.video-item {
  background: #f8f9fa;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.image-item img,
.ai-video {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.image-info,
.video-info {
  padding: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.scene-title {
  font-weight: 500;
  color: #333;
}

.image-type,
.video-status {
  font-size: 12px;
  color: #8492a6;
  padding: 2px 6px;
  border-radius: 4px;
  font-weight: 500;
}

/* 状态样式 */
.status-completed {
  background-color: #f0f9ff;
  color: #059669;
  border: 1px solid #10b981;
}

.status-processing {
  background-color: #fef3c7;
  color: #d97706;
  border: 1px solid #f59e0b;
}

.status-failed {
  background-color: #fef2f2;
  color: #dc2626;
  border: 1px solid #ef4444;
}

.status-unknown {
  background-color: #f3f4f6;
  color: #6b7280;
  border: 1px solid #9ca3af;
}

.video-processing {
  padding: 40px;
  text-align: center;
  color: #666;
}

.progress-info {
  margin-top: 20px;
  padding: 0 20px;
}

.progress-text {
  margin-top: 10px;
  font-size: 14px;
  color: #666;
}

/* 操作按钮 */
.result-actions {
  display: flex;
  gap: 15px;
  justify-content: center;
  margin-top: 30px;
}

/* 错误样式 */
.error-section {
  margin-top: 20px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .simplified-aigc-generator {
    padding: 15px;
  }

  .aigc-header {
    padding: 20px;
  }

  .aigc-header h2 {
    font-size: 1.5rem;
  }

  .feature-showcase {
    grid-template-columns: repeat(2, 1fr);
  }

  .generation-form,
  .result-section {
    padding: 20px;
  }

  .generate-btn {
    width: 100%;
  }

  .result-actions {
    flex-direction: column;
  }

  .images-grid,
  .videos-grid {
    grid-template-columns: 1fr;
  }
}
</style>
