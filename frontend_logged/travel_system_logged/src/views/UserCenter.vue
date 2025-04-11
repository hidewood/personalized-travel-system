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
import { findUserByEmail } from '@/mock/userData'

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

onMounted(() => {
  // 从 localStorage 获取当前登录用户信息
  const currentUser = localStorage.getItem('currentUser')
  console.log('当前用户信息:', currentUser) // 添加调试日志
  
  if (currentUser) {
    try {
      const userData = JSON.parse(currentUser)
      console.log('解析后的用户数据:', userData) // 添加调试日志
      
      if (userData && userData.email) {
        const user = findUserByEmail(userData.email)
        console.log('从 mock 数据中查找到的用户:', user) // 添加调试日志
        
        if (user) {
          userInfo.value = {
            username: user.username,
            email: user.email,
            avatar: user.avatar // 不需要额外处理，因为 findUserByEmail 已经处理了
          }
          console.log('设置用户信息:', userInfo.value) // 添加调试日志
          return // 如果成功找到用户信息，直接返回
        } else {
          console.error('未找到用户数据:', userData.email)
          ElMessage.error('用户数据不存在')
        }
      } else {
        console.error('用户数据格式不正确:', userData)
        ElMessage.error('用户数据格式不正确')
      }
    } catch (error) {
      console.error('解析用户数据失败:', error)
      ElMessage.error('解析用户数据失败')
    }
  } else {
    console.error('未找到登录信息')
    ElMessage.error('未登录或登录已过期')
  }
  
  // 如果执行到这里，说明出现了错误，需要重定向到登录页面
  router.push('/login')
})

const handleEditProfile = () => {
  ElMessage.info('编辑资料功能开发中')
}

const handleLogout = () => {
  localStorage.removeItem('currentUser')
  ElMessage.success('已退出登录')
  router.push('/login')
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