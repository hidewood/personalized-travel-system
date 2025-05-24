<template>
  <div class="travel-animation-generator">
    <div class="generator-header">
      <h2>旅游动画生成</h2>
      <p>基于旅游日记的图片、内容、视频生成动画脚本和扩写内容</p>
    </div>

    <div class="form-section">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="120px">
        <!-- 文章选择 -->
        <el-form-item label="选择日记" prop="article" required>
          <el-select
            v-model="form.article"
            filterable
            remote
            reserve-keyword
            placeholder="请输入文章标题或地点名称进行搜索"
            :remote-method="searchArticles"
            :loading="searchLoading"
            style="width: 100%"
            @change="handleArticleChange"
          >
            <el-option
              v-for="article in articleOptions"
              :key="article.article_id"
              :label="article.title"
              :value="article.article_id"
            >
              <div style="display: flex; justify-content: space-between;">
                <span>{{ article.title }}</span>
                <span style="color: #8492a6; font-size: 13px">
                  {{ article.location }}
                </span>
              </div>
            </el-option>
          </el-select>
          <div class="form-tip">
            支持输入文章标题或地点名称进行模糊搜索
          </div>
        </el-form-item>

        <!-- 动画风格 -->
        <el-form-item label="动画风格" prop="animationStyle">
          <el-radio-group v-model="form.animationStyle">
            <el-radio label="温馨">温馨治愈</el-radio>
            <el-radio label="活泼">活泼欢快</el-radio>
            <el-radio label="文艺">文艺清新</el-radio>
            <el-radio label="震撼">震撼大气</el-radio>
          </el-radio-group>
        </el-form-item>

        <!-- 动画时长 -->
        <el-form-item label="动画时长" prop="duration">
          <el-radio-group v-model="form.duration">
            <el-radio label="短片">短片 (30-60秒)</el-radio>
            <el-radio label="中等">中等 (1-3分钟)</el-radio>
            <el-radio label="长片">长片 (3-5分钟)</el-radio>
          </el-radio-group>
        </el-form-item>

        <!-- 重点元素 -->
        <el-form-item label="重点元素" prop="focusElements">
          <el-checkbox-group v-model="form.focusElements">
            <el-checkbox label="风景">自然风景</el-checkbox>
            <el-checkbox label="建筑">建筑特色</el-checkbox>
            <el-checkbox label="人物">人物活动</el-checkbox>
            <el-checkbox label="美食">美食展示</el-checkbox>
            <el-checkbox label="文化">文化元素</el-checkbox>
            <el-checkbox label="情感">情感表达</el-checkbox>
          </el-checkbox-group>
        </el-form-item>

        <!-- 生成按钮 -->
        <el-form-item>
          <el-button
            type="primary"
            @click="generateAnimation"
            :loading="loading"
            size="large"
            style="width: 200px"
          >
            <i class="el-icon-video-camera"></i>
            {{ getLoadingText() }}
          </el-button>
          <div v-if="loading" class="loading-tips">
            <p>AI正在生成动画脚本...</p>
            <p>这可能需要30-60秒，请耐心等待</p>
          </div>
        </el-form-item>
      </el-form>
    </div>

    <!-- 文章预览 -->
    <div v-if="selectedArticle" class="article-preview">
      <h3>日记预览</h3>
      <div class="preview-content">
        <div class="article-info">
          <h4>{{ selectedArticle.title }}</h4>
          <div class="article-meta">
            <span><i class="el-icon-location"></i> {{ selectedArticle.location }}</span>
            <span><i class="el-icon-time"></i> {{ formatDate(selectedArticle.created_at) }}</span>
          </div>
          <div class="media-count">
            <span><i class="el-icon-picture"></i> {{ getMediaCount().images }}张图片</span>
            <span><i class="el-icon-video-camera"></i> {{ getMediaCount().videos }}个视频</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 生成结果 -->
    <div v-if="generatedAnimation" class="result-section">
      <div class="result-header">
        <h3>生成的动画脚本</h3>
        <el-button @click="copyToClipboard" type="text">
          <i class="el-icon-document-copy"></i>
          复制脚本
        </el-button>
      </div>

      <div class="animation-content">
        <div class="animation-title">
          <h3>{{ selectedArticle?.title }} - 动画脚本</h3>
          <p class="animation-meta">风格: {{ form.animationStyle }} · 时长: {{ form.duration }}</p>
        </div>

        <!-- 动画脚本 -->
        <div v-if="generatedAnimation.animation_script" class="script-section">
          <h4>动画脚本</h4>
          <div class="script-overview">
            <div class="overview-item">
              <span class="label">总时长:</span>
              <span class="value">{{ generatedAnimation.animation_script.total_duration }}</span>
            </div>
            <div class="overview-item">
              <span class="label">场景数:</span>
              <span class="value">{{ generatedAnimation.animation_script.scenes?.length || 0 }}个</span>
            </div>
            <div class="overview-item">
              <span class="label">风格:</span>
              <span class="value">{{ generatedAnimation.animation_script.style }}</span>
            </div>
          </div>

          <div class="scenes-list">
            <div
              v-for="scene in generatedAnimation.animation_script.scenes"
              :key="scene.scene_number"
              class="scene-item"
            >
              <div class="scene-header">
                <span class="scene-number">场景 {{ scene.scene_number }}</span>
                <span class="scene-duration">{{ scene.duration }}</span>
              </div>
              <div class="scene-content">
                <div class="scene-description">
                  <h5>场景描述</h5>
                  <p>{{ scene.description }}</p>
                </div>
                <div class="scene-details">
                  <div class="detail-item">
                    <span class="detail-label">镜头角度:</span>
                    <span>{{ scene.camera_angle }}</span>
                  </div>
                  <div class="detail-item">
                    <span class="detail-label">配乐建议:</span>
                    <span>{{ scene.music_suggestion }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 扩写内容 -->
        <div v-if="generatedAnimation.expanded_content" class="expanded-section">
          <h4>扩写内容</h4>
          <div class="expanded-box">
            <p>{{ generatedAnimation.expanded_content }}</p>
          </div>
        </div>

        <!-- 视频文案 -->
        <div v-if="generatedAnimation.video_caption" class="caption-section">
          <h4>视频文案</h4>
          <div class="caption-box">
            <p>{{ generatedAnimation.video_caption }}</p>
          </div>
        </div>

        <!-- 媒体使用建议 -->
        <div v-if="generatedAnimation.media_usage" class="media-section">
          <h4>媒体使用建议</h4>
          <div class="media-grid">
            <div
              v-for="media in generatedAnimation.media_usage"
              :key="media.usage_scene"
              class="media-item"
            >
              <div class="media-type">{{ media.media_type }}</div>
              <div class="media-scene">{{ media.usage_scene }}</div>
              <div class="media-effect">{{ media.effect }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 错误信息 -->
    <div v-if="error" class="error-section">
      <el-alert :title="error" type="error" show-icon />
    </div>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import aiApi from '@/api/ai'
import searchApi from '@/api/search'

export default {
  name: 'TravelAnimationGenerator',
  emits: ['generated'],
  setup(props, { emit }) {
    const formRef = ref(null)
    const loading = ref(false)
    const searchLoading = ref(false)
    const error = ref('')
    const generatedAnimation = ref(null)
    const articleOptions = ref([])
    const selectedArticle = ref(null)

    const form = reactive({
      article: null,
      animationStyle: '温馨',
      duration: '中等',
      focusElements: ['风景', '情感']
    })

    const rules = {
      article: [
        { required: true, message: '请选择一篇旅游日记', trigger: 'change' }
      ]
    }

    // 搜索文章
    const searchArticles = async (query) => {
      if (!query) {
        articleOptions.value = []
        return
      }

      searchLoading.value = true
      try {
        const response = await searchApi.fuzzySearchArticles(query, 10)
        if (response.data.code === 0) {
          articleOptions.value = response.data.data
        }
      } catch (error) {
        console.error('搜索文章失败:', error)
      } finally {
        searchLoading.value = false
      }
    }

    // 处理文章选择变化
    const handleArticleChange = (articleId) => {
      selectedArticle.value = articleOptions.value.find(
        article => article.article_id === articleId
      )
    }

    // 格式化日期
    const formatDate = (dateString) => {
      if (!dateString) return '未知'
      return new Date(dateString).toLocaleDateString('zh-CN')
    }

    // 获取媒体文件数量
    const getMediaCount = () => {
      if (!selectedArticle.value) return { images: 0, videos: 0 }

      const article = selectedArticle.value
      let images = 0
      let videos = 0

      // 计算图片数量
      const imageFields = ['image_url', 'image_url_2', 'image_url_3', 'image_url_4', 'image_url_5', 'image_url_6']
      imageFields.forEach(field => {
        if (article[field]) images++
      })

      // 计算视频数量
      const videoFields = ['video_url', 'video_url_2', 'video_url_3']
      videoFields.forEach(field => {
        if (article[field]) videos++
      })

      return { images, videos }
    }

    // 获取加载文本
    const getLoadingText = () => {
      return loading.value ? '生成中...' : '生成动画'
    }

    // 生成动画脚本
    const generateAnimation = async () => {
      try {
        await formRef.value.validate()

        loading.value = true
        error.value = ''
        generatedAnimation.value = null

        const requestData = {
          article_id: form.article,
          animation_style: form.animationStyle,
          duration: form.duration,
          focus_elements: form.focusElements.join(', ')
        }

        console.log('发送AI动画生成请求:', requestData)
        const response = await aiApi.generateTravelAnimation(requestData)

        console.log('AI API响应:', response)

        if (response.code === 0) {
          generatedAnimation.value = response.data.animation
          emit('generated', generatedAnimation.value)
          ElMessage.success('动画脚本生成成功！')
        } else {
          error.value = response.message || '生成失败'
          console.error('AI生成失败:', response)
          ElMessage.error(`生成失败: ${error.value}`)
        }
      } catch (error) {
        console.error('生成动画脚本失败:', error)
        console.error('错误详情:', error.response?.data)

        let errorMessage = '生成失败，请稍后重试'

        if (error.code === 'ECONNABORTED' || error.message.includes('timeout')) {
          errorMessage = 'AI生成超时，请稍后重试'
        } else if (error.response?.data?.message) {
          errorMessage = `生成失败: ${error.response.data.message}`
        } else if (error.message) {
          if (error.message.includes('Network Error')) {
            errorMessage = '网络连接错误，请检查网络连接后重试'
          } else {
            errorMessage = `生成失败: ${error.message}`
          }
        }

        error.value = errorMessage
        ElMessage.error(errorMessage)
      } finally {
        loading.value = false
      }
    }

    // 复制到剪贴板
    const copyToClipboard = async () => {
      try {
        const animationText = formatAnimationForCopy(generatedAnimation.value, selectedArticle.value, form)
        await navigator.clipboard.writeText(animationText)
        ElMessage.success('动画脚本已复制到剪贴板')
      } catch (error) {
        console.error('复制失败:', error)
        ElMessage.error('复制失败')
      }
    }

    // 格式化动画脚本用于复制
    const formatAnimationForCopy = (animation, article, formData) => {
      let text = `${article?.title || '旅游日记'} - 动画脚本\n\n`
      text += `风格: ${formData.animationStyle}\n`
      text += `时长: ${formData.duration}\n`
      text += `重点元素: ${formData.focusElements.join(', ')}\n\n`

      if (animation.animation_script) {
        text += `动画脚本:\n`
        text += `总时长: ${animation.animation_script.total_duration}\n`
        text += `场景数: ${animation.animation_script.scenes?.length || 0}个\n\n`

        if (animation.animation_script.scenes) {
          animation.animation_script.scenes.forEach(scene => {
            text += `场景 ${scene.scene_number} (${scene.duration}):\n`
            text += `描述: ${scene.description}\n`
            text += `镜头: ${scene.camera_angle}\n`
            text += `配乐: ${scene.music_suggestion}\n\n`
          })
        }
      }

      if (animation.expanded_content) {
        text += `扩写内容:\n${animation.expanded_content}\n\n`
      }

      if (animation.video_caption) {
        text += `视频文案:\n${animation.video_caption}\n`
      }

      return text
    }

    // 初始化时加载热门文章
    onMounted(async () => {
      try {
        const response = await searchApi.fuzzySearchArticles('', 10)
        if (response.data.code === 0) {
          articleOptions.value = response.data.data
        }
      } catch (error) {
        console.error('加载热门文章失败:', error)
      }
    })

    return {
      formRef,
      form,
      rules,
      loading,
      searchLoading,
      error,
      generatedAnimation,
      articleOptions,
      selectedArticle,
      searchArticles,
      handleArticleChange,
      formatDate,
      getMediaCount,
      getLoadingText,
      generateAnimation,
      copyToClipboard
    }
  }
}
</script>

<style scoped>
.travel-animation-generator {
  max-width: 900px;
  margin: 0 auto;
}

.generator-header {
  text-align: center;
  margin-bottom: 40px;
}

.generator-header h2 {
  color: #333;
  margin-bottom: 10px;
}

.generator-header p {
  color: #666;
  font-size: 1rem;
}

.form-section {
  background: #f8f9fa;
  padding: 30px;
  border-radius: 15px;
  margin-bottom: 30px;
}

.form-tip {
  color: #909399;
  font-size: 12px;
  margin-top: 5px;
}

.loading-tips {
  margin-top: 15px;
  padding: 15px;
  background: #f0f9ff;
  border: 1px solid #bfdbfe;
  border-radius: 8px;
  color: #1e40af;
  text-align: center;
}

.loading-tips p {
  margin: 5px 0;
  font-size: 0.9rem;
}

.loading-tips p:first-child {
  font-weight: 600;
}

.article-preview {
  background: #f8f9fa;
  padding: 25px;
  border-radius: 15px;
  margin-bottom: 30px;
}

.article-preview h3 {
  color: #333;
  margin-bottom: 20px;
}

.preview-content {
  background: white;
  padding: 20px;
  border-radius: 10px;
}

.article-info h4 {
  color: #333;
  margin-bottom: 10px;
  font-size: 1.2rem;
}

.article-meta,
.media-count {
  display: flex;
  gap: 20px;
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 10px;
}

.article-meta span,
.media-count span {
  display: flex;
  align-items: center;
  gap: 5px;
}

.result-section {
  margin-top: 30px;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 2px solid #e9ecef;
}

.animation-content {
  background: #f8f9fa;
  padding: 30px;
  border-radius: 15px;
}

.animation-title h3 {
  color: #333;
  margin-bottom: 5px;
  font-size: 1.8rem;
}

.animation-meta {
  color: #666;
  font-size: 1rem;
  margin-bottom: 20px;
}

.script-section h4,
.expanded-section h4,
.caption-section h4,
.media-section h4 {
  color: #333;
  margin-bottom: 15px;
  font-size: 1.2rem;
}

.script-overview {
  display: flex;
  gap: 30px;
  background: white;
  padding: 20px;
  border-radius: 10px;
  margin-bottom: 20px;
}

.overview-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.overview-item .label {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.overview-item .value {
  color: #333;
  font-weight: 600;
  font-size: 1.1rem;
}

.scenes-list {
  margin-bottom: 20px;
}

.scene-item {
  background: white;
  border-radius: 10px;
  margin-bottom: 15px;
  overflow: hidden;
  border-left: 4px solid #e6a23c;
}

.scene-header {
  background: #fdf6ec;
  padding: 15px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.scene-number {
  font-weight: 600;
  color: #333;
  font-size: 1.1rem;
}

.scene-duration {
  color: #e6a23c;
  font-weight: 600;
  font-size: 0.9rem;
}

.scene-content {
  padding: 20px;
}

.scene-description h5 {
  color: #333;
  margin-bottom: 10px;
  font-size: 1rem;
}

.scene-description p {
  color: #666;
  line-height: 1.6;
  margin-bottom: 15px;
}

.scene-details {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

.detail-item {
  display: flex;
  flex-direction: column;
}

.detail-label {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.expanded-box,
.caption-box {
  background: white;
  padding: 20px;
  border-radius: 10px;
  border-left: 4px solid #67c23a;
  margin-bottom: 20px;
}

.expanded-box p,
.caption-box p {
  margin: 0;
  line-height: 1.8;
  color: #333;
  font-size: 1rem;
}

.media-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
}

.media-item {
  background: white;
  padding: 20px;
  border-radius: 10px;
  border-left: 3px solid #409eff;
}

.media-type {
  font-weight: 600;
  color: #333;
  margin-bottom: 8px;
  font-size: 1.1rem;
}

.media-scene {
  color: #666;
  margin-bottom: 8px;
  line-height: 1.6;
}

.media-effect {
  color: #409eff;
  font-size: 0.9rem;
  font-style: italic;
}

.error-section {
  margin-top: 20px;
}

@media (max-width: 768px) {
  .result-header {
    flex-direction: column;
    gap: 15px;
  }

  .article-meta,
  .media-count {
    flex-direction: column;
    gap: 10px;
  }

  .script-overview {
    flex-direction: column;
    gap: 15px;
  }

  .scene-details {
    grid-template-columns: 1fr;
  }

  .media-grid {
    grid-template-columns: 1fr;
  }
}
</style>
