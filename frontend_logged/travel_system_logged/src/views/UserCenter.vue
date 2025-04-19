<template>
  <div class="user-center">
    <el-card class="user-card">
      <div class="user-header">
        <el-avatar :size="100" :src="avatarUrl" />
        <h2>{{ userInfo.username }}</h2>
        <p>{{ userInfo.email }}</p>
      </div>
      
      <div class="user-actions">
        <el-button type="primary" @click="handleEditProfile">编辑资料</el-button>
        <el-button type="danger" @click="handleLogout">退出登录</el-button>
      </div>
      
      <div class="user-stats">
        <div class="stat-item">
          <h3>0</h3>
          <p>收藏</p>
        </div>
        <div class="stat-item">
          <h3>0</h3>
          <p>评论</p>
        </div>
        <div class="stat-item">
          <h3>0</h3>
          <p>点赞</p>
        </div>
      </div>
    </el-card>
    
    <el-card class="user-content">
      <el-tabs v-model="activeTab">
        <el-tab-pane label="我的收藏" name="favorites">
          <div class="empty-content">
            <el-empty description="暂无收藏内容" />
          </div>
        </el-tab-pane>
        <el-tab-pane label="我的评论" name="comments">
          <div class="empty-content">
            <el-empty description="暂无评论内容" />
          </div>
        </el-tab-pane>
        <el-tab-pane label="我的点赞" name="likes">
          <div class="empty-content">
            <el-empty description="暂无点赞内容" />
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus' 
// 替换 mock 导入为实际 API
import { getCurrentUser, logout } from '@/api/auth'

const router = useRouter()
const userInfo = ref({
  username: '',
  email: '',
  avatar: null
})
const activeTab = ref('favorites')

// 计算属性：获取头像URL
const avatarUrl = computed(() => {
  // 如果用户有头像，则使用用户头像，否则使用默认头像
  return userInfo.value.avatar || '/belog.jpg'
})

onMounted(async () => {
  try {
    const response = await getCurrentUser()
    if (response.status === 'success') {
      userInfo.value = {
        username: response.user.username,
        email: response.user.email,
        avatar: response.user.avatar
      }
    } else {
      ElMessage.error('获取用户信息失败')
      router.push('/')
    }
  } catch (error) {
    console.error('获取用户信息失败:', error)
    ElMessage.error('获取用户信息失败')
    router.push('/')
  }
})

const handleEditProfile = () => {
  ElMessage.info('编辑资料功能开发中')
}

const handleLogout = async () => {
  try {
    await logout()
  ElMessage.success('已退出登录')
  router.push('/')
  } catch (error) {
    console.error('登出失败:', error)
    ElMessage.error('登出失败')
  }
}
</script>

<style scoped>
.user-center {
  max-width: 1200px;
  margin: 20px auto;
  padding: 0 20px;
}

.user-card {
  margin-bottom: 20px;
}

.user-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px 0;
}

.user-header h2 {
  margin: 10px 0 5px;
  font-size: 24px;
}

.user-header p {
  color: #666;
  margin: 0;
}

.user-actions {
  display: flex;
  justify-content: center;
  gap: 15px;
  margin: 20px 0;
}

.user-stats {
  display: flex;
  justify-content: space-around;
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #eee;
}

.stat-item {
  text-align: center;
}

.stat-item h3 {
  font-size: 24px;
  margin: 0;
  color: #409EFF;
}

.stat-item p {
  margin: 5px 0 0;
  color: #666;
}

.user-content {
  min-height: 300px;
}

.empty-content {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 200px;
}
</style> 