/* eslint-disable */
<template>
  <div id="app">
    <!-- 导航栏只在非登录页面显示 -->
    <el-header class="global-header" v-if="!isLoginPage">
      <div class="header-container">
        <!-- 添加点击事件的logo区域 -->
        <div class="header-title" @click="goToHome">
          <img
            src="@/assets/logo.png"
            alt="系统图标"
            class="header-logo"
            @click.stop="goToHome"
          >
          <component :is="TravelIcon" class="header-icon" />
          <span class="header-text">鸿雁智游</span>
        </div>
        <div class="header-right">
           <div class="avatar-container" @click="handleAvatarClick">
                <img
                    :src="avatarUrl"
                    alt="用户头像"
                    class="right-image"
                >
            </div>
            <div class="avatar-text" @click="handleTextClick">{{ avatarText }}</div>
        </div>

      </div>
    </el-header>

    <LoginDialog ref="loginDialogRef" />

    <el-dialog
      v-model="avatarDialogVisible"
      title="更换头像"
      width="400px"
      :close-on-click-modal="false"
    >
      <div class="avatar-upload-container">
        <div class="avatar-preview">
          <img :src="avatarPreview || require('@/assets/belog.jpg')" alt="头像预览" class="preview-image">
        </div>
        <div class="avatar-upload-actions">
          <el-upload
            class="avatar-uploader"
            action="#"
            :show-file-list="false"
            :before-upload="beforeAvatarUpload"
            :http-request="handleAvatarUpload"
          >
            <el-button type="primary">选择图片</el-button>
          </el-upload>
          <el-button type="success" @click="saveAvatar" :disabled="!avatarPreview">保存</el-button>
        </div>
      </div>
    </el-dialog>

    <main class="main-wrapper" :class="{ 'no-header': isLoginPage }">
      <router-view />
    </main>

    <el-footer class="global-footer" v-if="!isLoginPage">
      <p>© 2025 旅行助手 版权所有 | 北京邮电大学 计算机学院（国家示范性软件学院）</p>
    </el-footer>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { ElMessage } from 'element-plus'
import LoginDialog from '@/components/LoginDialog.vue'
const backendBaseUrl = 'http://localhost:5000'; // 后端地址
import defaultAvatar from '@/assets/belog.jpg';
const route = useRoute()
const router = useRouter()
const store = useStore()
const loginDialogRef = ref(null)
const avatarDialogVisible = ref(false)
const avatarPreview = ref('')

const goToHome = () => {
  // 直接跳转到首页，不做任何检查
  // 因为首页的路由守卫会处理权限问题
  router.push('/home')
}
// 使用Vuex store获取用户信息
const userInfo = computed(() => {
  // 优先使用Vuex中的用户信息
  if (store.getters.isAuthenticated && store.getters.currentUser) {
    return {
      username: store.getters.currentUser.username,
      email: store.getters.currentUser.email,
      avatar: store.getters.currentUser.avatar
    }
  }

  // 兼容旧版本：从localStorage获取
  const currentUser = localStorage.getItem('currentUser')
  if (currentUser) {
    try {
      const userData = JSON.parse(currentUser)

      // 如果Vuex中没有用户信息，但localStorage有，则同步到Vuex
      if (!store.getters.isAuthenticated) {
        const token = localStorage.getItem('token')
        if (token) {
          store.dispatch('login', { user: userData, token })
        }
      }

      return {
        username: userData.username,
        email: userData.email,
        avatar: avatarUrl.value // 统一用 avatarUrl
      }
    } catch (e) {
      console.error('解析用户信息出错:', e)
    }
  }

  return {
    username: 'guest',
    email: '',
    avatar: defaultAvatar
  }
})
function getFullAvatarUrl(avatarPath) {
  if (!avatarPath) return defaultAvatar;
  if (typeof avatarPath === 'string') {
    if (avatarPath.startsWith('/uploads/')) {
      return backendBaseUrl + avatarPath;
    }
    if (
      avatarPath.startsWith('http://') ||
      avatarPath.startsWith('https://') ||
      avatarPath.startsWith('data:image')
    ) {
      return avatarPath;
    }
  }
  return defaultAvatar;
}
const avatarUrl = computed(() => {
  // 假设 userInfo 是响应式对象，包含 avatar 字段
  return getFullAvatarUrl(userInfo.value?.avatar)
})
// const avatarUrl = computed(() => {
//   const currentUser = localStorage.getItem('currentUser');
//   if (currentUser) {
//     const userData = JSON.parse(currentUser);
//     return getFullAvatarUrl(userData.avatar);
//   }
//   return defaultAvatar;
// });


// 判断当前是否为登录页面
const isLoginPage = computed(() => {
  return route.name === 'LoginEntry'
})

function updateUserInfo() {
  // 触发响应式更新
  userInfoTrigger.value++
}

const avatarText = computed(() => {
  // 优先使用Vuex中的登录状态
  if (store.getters.isAuthenticated) {
    return '个人中心'
  }

  // 兼容旧版本：从localStorage获取
  const currentUser = localStorage.getItem('currentUser')
  return currentUser ? '个人中心' : '注册/登录'
})

const handleAvatarClick = () => {
  // 优先使用Vuex中的登录状态
  if (!store.getters.isAuthenticated) {
    // 检查localStorage兼容旧版本
    const currentUser = localStorage.getItem('currentUser')
    if (!currentUser) {
      loginDialogRef.value?.show()
    } else {
      // 如果localStorage有但Vuex没有，同步到Vuex
      try {
        const userData = JSON.parse(currentUser)
        const token = localStorage.getItem('token')
        if (token) {
          store.dispatch('login', { user: userData, token })
        }
        avatarDialogVisible.value = true
      } catch (e) {
        console.error('解析用户信息出错:', e)
        loginDialogRef.value?.show()
      }
    }
  } else {
    //已登录用户点击显示头像上传对话框
    avatarDialogVisible.value = true
  }
}

// 处理文字点击
const handleTextClick = () => {
  // 优先使用Vuex中的登录状态
  if (!store.getters.isAuthenticated) {
    // 检查localStorage兼容旧版本
    const currentUser = localStorage.getItem('currentUser')
    if (!currentUser) {
      // 未登录用户点击显示登录对话框
      loginDialogRef.value?.show()
    } else {
      // 如果localStorage有但Vuex没有，同步到Vuex
      try {
        const userData = JSON.parse(currentUser)
        const token = localStorage.getItem('token')
        if (token) {
          store.dispatch('login', { user: userData, token })
        }
        router.push('/user-center')
      } catch (e) {
        console.error('解析用户信息出错:', e)
        loginDialogRef.value?.show()
      }
    }
  } else {
    // 已登录用户点击跳转到个人中心页面
    router.push('/user-center')
  }
}

// 头像上传前的验证
const beforeAvatarUpload = (file) => {
  const isJPG = file.type === 'image/jpeg' || file.type === 'image/png'
  const isLt2M = file.size / 1024 / 1024 < 2

  if (!isJPG) {
    ElMessage.error('上传头像图片只能是 JPG/PNG 格式!')
  }
  if (!isLt2M) {
    ElMessage.error('上传头像图片大小不能超过 2MB!')
  }
  return isJPG && isLt2M
}

// 处理头像上传
const handleAvatarUpload = (options) => {
  const file = options.file
  // 将文件转换为 base64
  const reader = new FileReader()
  reader.readAsDataURL(file)
  reader.onload = () => {
    avatarPreview.value = reader.result
  }
}
import { onMounted, onUnmounted } from 'vue'
onMounted(() => {
  window.addEventListener('user-avatar-updated', updateUserInfo)
})
onUnmounted(() => {
  window.removeEventListener('user-avatar-updated', updateUserInfo)
})
// 保存头像
const saveAvatar = () => {
  if (avatarPreview.value) {
    // 优先使用Vuex
    if (store.getters.isAuthenticated && store.getters.currentUser) {
      const user = { ...store.getters.currentUser, avatar: avatarPreview.value }
      store.commit('SET_USER', user)
      ElMessage.success('头像更新成功')
      avatarDialogVisible.value = false
      return
    }

    // 兼容旧版本：从localStorage获取
    try {
      const currentUser = JSON.parse(localStorage.getItem('currentUser'))
      if (currentUser) {
        currentUser.avatar = avatarPreview.value
        localStorage.setItem('currentUser', JSON.stringify(currentUser))

        // 同步到Vuex
        const token = localStorage.getItem('token')
        if (token) {
          store.dispatch('login', { user: currentUser, token })
        }

        ElMessage.success('头像更新成功')
        avatarDialogVisible.value = false
      }
    } catch (e) {
      console.error('保存头像出错:', e)
      ElMessage.error('保存头像失败')
    }
  }
}
</script>

<style scoped>
.header-title:hover {
  color: #409EFF;
}

.header-logo {
  cursor: pointer;
  transition: transform 0.3s ease;
}

.header-logo:hover {
  transform: scale(1.05);
  filter: brightness(1.1);
}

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

.main-wrapper.no-header {
  min-height: 100vh;
  padding: 0;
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
.right-image {
  position: absolute;
  display: block;
  right: 20px; /* 距离右侧20px */
  width: 40px;
  height: 40px;
  border-radius: 50%;  /* 关键属性：设置为50%得到正圆形 */
  object-fit: cover;   /* 保持图片比例 */
  border: 2px solid #fff; /* 可选：添加白色边框 */
  box-shadow: 0 2px 4px rgba(0,0,0,0.1); /* 可选：添加阴影 */
  cursor: pointer; /* 添加指针样式 */
  transition: transform 0.3s ease; /* 添加过渡效果 */
}
.right-image:hover {
  transform: scale(1.1); /* 悬停时放大效果 */
}
.header-right {
  display: flex;
  align-items: center;
}
.avatar-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px; /* 图片和文字的间距 */
  justify-content: center;
  position: relative;
}
.avatar-text {
  font-size: 12px; /* 小字号 */
  color: #f5f7fa; /* 改为白色，提高可读性 */
  white-space: nowrap; /* 防止文字换行 */
  text-align: center;
  cursor: pointer; /* 添加指针样式 */
  transition: color 0.3s ease; /* 添加过渡效果 */
}
.avatar-text:hover {
  color: #e6f7ff; /* 悬停时颜色变化 */
}

/* 头像上传对话框样式 */
.avatar-upload-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

.avatar-preview {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid #dcdfe6;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.preview-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-upload-actions {
  display: flex;
  gap: 10px;
  margin-top: 10px;
}
</style>