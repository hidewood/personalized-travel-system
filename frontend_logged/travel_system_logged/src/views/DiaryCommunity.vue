<template>
    <div class="diary-community">
      <!-- 页面头部 -->
      <div class="community-header">
        <h1 class="community-title">旅行游记社区</h1>
        <div class="community-actions">
          <el-button type="primary" @click="handlePostClick">
            <el-icon><Plus /></el-icon> 发布游记
          </el-button>
        </div>
      </div>
  
      <!-- 游记列表 -->
      <div class="diary-list" v-if="diaryList.length">
        <el-row :gutter="20">
          <el-col :span="24" v-for="diary in diaryList" :key="diary.id">
            <el-card class="diary-card">
              <div class="diary-header">
                <div class="author-info">
                  <img :src="diary.author.avatar" class="author-avatar">
                  <div>
                    <h3 class="author-name">{{ diary.author.username }}</h3>
                    <span class="post-date">{{ formatDate(diary.createTime) }}</span>
                  </div>
                </div>
                <el-button 
                  type="text" 
                  icon="el-icon-more" 
                  class="more-button"
                ></el-button>
              </div>
  
              <div class="diary-content">
                <h2 class="diary-title">{{ diary.title }}</h2>
                <p class="diary-excerpt">{{ diary.content.substring(0, 150) }}...</p>
                
                <div class="diary-media">
                  <img 
                    v-for="(img, index) in diary.images" 
                    :key="index" 
                    :src="img" 
                    class="diary-image"
                  >
                </div>
              </div>
  
              <div class="diary-footer">
                <div class="diary-stats">
                  <el-icon><Message /></el-icon>
                  <span>{{ diary.commentsCount }}评论</span>
                  <el-icon><Star /></el-icon>
                  <span>{{ diary.likes }}点赞</span>
                </div>
                <el-button type="primary" @click="handleViewClick(diary)">
                  阅读全文
                </el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
  
      <!-- 空状态 -->
      <div class="empty-state" v-else>
        <el-empty description="暂无游记，快来发布第一条吧！">
          <template #empty>
            <el-button type="primary" @click="handlePostClick">
              <el-icon><Plus /></el-icon> 发布游记
            </el-button>
          </template>
        </el-empty>
      </div>
  
      <!-- 发布游记对话框 -->
      <el-dialog
        v-model="postDialogVisible"
        title="发布旅行游记"
        width="800px"
      >
        <template #content>
          <el-form :model="newDiary" label-width="100px">
            <el-form-item label="标题" prop="title" rules={[{ required: true }]}>
              <el-input v-model="newDiary.title" placeholder="请输入游记标题"></el-input>
            </el-form-item>
            
            <el-form-item label="内容" prop="content" rules={[{ required: true }]}>
              <el-input 
                v-model="newDiary.content" 
                type="textarea" 
                placeholder="请输入游记内容"
                :rows="8"
              ></el-input>
            </el-form-item>
            
            <el-form-item label="图片上传">
              <el-upload
                class="avatar-uploader"
                action="#"
                :show-file-list="false"
                :on-change="handleImageUpload"
                multiple
              >
                <el-button type="primary">上传图片</el-button>
              </el-upload>
              <div class="preview-images">
                <img 
                  v-for="(img, index) in newDiary.images" 
                  :key="index" 
                  :src="img" 
                  class="preview-image"
                >
              </div>
            </el-form-item>
          </el-form>
        </template>
        
        <template #footer>
          <span class="dialog-footer">
            <el-button @click="postDialogVisible = false">取消</el-button>
            <el-button type="primary" @click="handlePostSubmit">发布</el-button>
          </span>
        </template>
      </el-dialog>
    </div>
  </template>
  
  <script setup>
  import { ref, reactive } from 'vue'
  import { Plus, Message, Star } from '@element-plus/icons-vue'
  import { format } from 'date-fns' 
  import { ElMessage } from 'element-plus'
  import { useRouter } from 'vue-router'

  const router = useRouter()
  
  // 模拟数据
  const diaryList = ref([
    {
      id: 1,
      title: '云南大理古城漫游',
      content: '这次的大理之行让我深深着迷...（此处为示例内容）',
      author: {
        username: '旅行达人',
        avatar: require('@/assets/belog.jpg')
      },
      createTime: Date.now() - 86400000 * 2,
      images: [
        'https://via.placeholder.com/800x600/FFD93D/000000?text=大理古城',
        'https://via.placeholder.com/800x600/3D8BFF/FFFFFF?text=洱海风光'
      ],
      commentsCount: 24,
      likes: 156
    },
    // 更多模拟数据...
  ])
  
  // 发布相关状态
  const postDialogVisible = ref(false)
  const newDiary = reactive({
    title: '',
    content: '',
    images: []
  })
  
  // 图片上传处理
  const handleImageUpload = (file) => {
    const reader = new FileReader()
    reader.onload = (e) => {
      newDiary.images.push(e.target.result)
    }
    reader.readAsDataURL(file.raw)
  }
  
  // 时间格式化
  const formatDate = (timestamp) => {
    return format(new Date(timestamp), 'yyyy-MM-dd HH:mm')
  }
  
  // 对话框控制
  const handlePostClick = () => {
    postDialogVisible.value = true
  }
  
  const handlePostSubmit = () => {
    // 这里应该调用API提交数据
    console.log('提交的游记数据：', newDiary)
    postDialogVisible.value = false
    ElMessage.success('游记发布成功')
    // 重置表单
    newDiary.title = ''
    newDiary.content = ''
    newDiary.images = []
  }
  
  // 查看详情
  const handleViewClick = (diary) => {
    router.push(`/diary/detail/${diary.id}`)
  }
  </script>
  
  <style scoped>
  .diary-community {
    padding-bottom: 2rem;
  }
  
  .community-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
  }
  
  .community-title {
    font-size: 2.4rem;
    color: #2c3e50;
    margin: 0;
  }
  
  .community-actions {
    display: flex;
    gap: 1rem;
  }
  
  .diary-list {
    margin-bottom: 2rem;
  }
  
  .diary-card {
    margin-bottom: 1.5rem;
  }
  
  .diary-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }
  
  .author-info {
    display: flex;
    align-items: center;
    gap: 1rem;
  }
  
  .author-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
  }
  
  .diary-content {
    margin-bottom: 1.5rem;
  }
  
  .diary-title {
    font-size: 1.8rem;
    margin: 0 0 0.5rem;
    color: #2c3e50;
  }
  
  .diary-excerpt {
    color: #666;
    font-size: 1.1rem;
    line-height: 1.6;
  }
  
  .diary-media {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
    gap: 10px;
    margin: 1rem 0;
  }
  
  .diary-image {
    width: 100%;
    height: 120px;
    object-fit: cover;
    border-radius: 4px;
  }
  
  .diary-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  
  .diary-stats {
    display: flex;
    align-items: center;
    gap: 1.5rem;
    color: #666;
  }
  
  .empty-state {
    text-align: center;
    padding: 4rem 0;
  }
  
  /* 对话框样式 */
  .preview-images {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 10px;
  }
  
  .preview-image {
    width: 120px;
    height: 120px;
    object-fit: cover;
    border-radius: 4px;
  }
  
  .dialog-footer {
    display: flex;
    justify-content: flex-end;
    gap: 1rem;
  }
  </style>