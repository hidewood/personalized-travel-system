<template>
  <div class="page-container"> 
  <el-card class="user-card" :style="{ backgroundImage: `url(${userCenterBack})` }">
  <div class="user-info-bar">
    <!-- 左侧：头像 + 名字邮箱 -->
    <div class="user-left">
  <div class="avatar-wrapper">
    <el-avatar  v-if="avatarUrl" 
      :size="100" 
      :src="avatarUrl" 
      @click="handleAvatarClick"
      style="cursor: pointer"
    />
    <div class="add-icon" @click="handleshareDiary">
  <svg viewBox="0 0 1024 1024" width="20" height="20" fill="white">
    <!-- 垂直线（保持不变） -->
    <path d="M474 152m50 0q50 0 50 50v620q0 50-50 50t-50-50V202q0-50 50-50Z" />
    <!-- 水平线（左边加长） -->
    <path d="M10 474m50 0q50 0 50 50t-50 50h824q50 0 50-50t-50-50H150Z" />
  </svg>
</div>
  </div>
  <div class="user-basic">
    <h2 @click="handleUsernameClick" style="cursor: pointer">{{ userInfo.username }}</h2>
      <p @click="handleEmailClick" style="cursor: pointer">{{ userInfo.email }}</p>
  </div>
</div> 
    <!-- 右侧：统计信息 -->
    <div class="user-right">
      <div class="stat-item">
        <h3>0</h3>
        <el-button @click="handleFavoritesClick"  class="shoucang">我的收藏</el-button>
      </div>
      <div class="stat-item">
        <h3>0</h3>
        <el-button @click="handlecommentClick"  class="shoucang">我的评论</el-button>
      </div>
      <div class="stat-item">
        <h3>0</h3>
        <el-button @click="handlezanClick"  class="shoucang">我的点赞</el-button>
      </div>
    </div>
  </div>

  <div class="user-actions">
    <el-button class="xhs-button primary" @click="handleEditProfile">编辑资料</el-button>
    <el-button class="xhs-button danger" @click="handleLogout">退出登录</el-button>
  </div>
</el-card>
<div class="diary-container"> 
    <div class="background-layer"></div>
    <el-card class="content-card">
      <el-tabs v-model="activeTab">
        <el-tab-pane name="favorites">
          <template #label>
            <span class="custom-tab-label">我的日记</span>
          </template>
          <!-- 内容区域 -->
                    <div class="diary-list-or-empty" v-if="userInfo.id">
                      <template v-if="diaryList && diaryList.length">
                        <el-row :gutter="20">
                          <el-col :span="24" v-for="diary in diaryList" :key="diary.id">
                            <el-card class="diary-card">
                              <div class="diary-header">
                                <div class="author-info">
                                  <img :src="avatarUrl" class="author-avatar">
                                  <div>
                                    <h3 class="author-name">{{ userInfo.username }}</h3>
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
                                  <div class="stats-row">
                                    <el-icon><Message /></el-icon>
                                    <span>{{ diary.commentsCount }}评论</span>
                                    <el-icon><Star /></el-icon>
                                    <span>{{ diary.likes }}点赞</span>
                                  </div>
                                </div>
                              </div>
                              <el-button type="primary" class="detail" @click="handleViewClick(diary)">
                                详情...
                              </el-button>
                            </el-card>
                          </el-col>
                        </el-row>
                      </template>
                      <template v-else>
                        <div class="empty-state">
                          <el-empty description="暂无游记，快来发布第一条吧！">
                            <template #default>
                              <el-button type="primary" @click="handlePostClick">
                                <el-icon><Plus /></el-icon> 发布游记
                              </el-button>
                            </template>
                          </el-empty>
                        </div>
                      </template>
                    </div>
 
       
        </el-tab-pane>
      </el-tabs>
      <div @click="handleshareDiary" class="memory-corner">
        <span>留下美好瞬间...</span>
      </div>
    </el-card>
  </div>
  <el-dialog
  v-model="editProfileDialogVisible"
  title="编辑个人资料"
  width="500px"
  :close-on-click-modal="false"
>
  <el-form :model="editForm" label-width="80px">
    <el-form-item label="头像">
      <el-upload
        class="avatar-uploader"
        action=""   
        :show-file-list="false"
        :before-upload="beforeAvatarUpload"
      >
        <img v-if="editForm.avatarUrl" :src="editForm.avatarUrl" class="avatar" />
        <i v-else class="el-icon-plus avatar-uploader-icon"></i>
      </el-upload>
    </el-form-item>
    <el-form-item label="用户名">
      <el-input v-model="editForm.username"></el-input>
    </el-form-item>
    <el-form-item label="邮箱">
      <el-input v-model="editForm.email"></el-input>
    </el-form-item>
    <el-form-item label="新密码">
      <el-input v-model="editForm.password" type="password" autocomplete="off"></el-input>
    </el-form-item>
    <el-form-item label="确认密码">
      <el-input v-model="editForm.confirmPassword" type="password" autocomplete="off"></el-input>
    </el-form-item>
  </el-form>
  <template #footer>
    <el-button @click="editProfileDialogVisible = false">取消</el-button>
    <el-button type="primary" @click="submitEditProfile">保存</el-button>
  </template>
</el-dialog>
  <el-dialog
    v-model="postMemoryDialogVisible"
    title="发布新的游记"
    width="700px"
    :close-on-click-modal="false"
  >
    <el-form :model="newMemory" label-width="80px">
      <el-form-item label="标题" prop="title">
        <el-input v-model="newMemory.title" placeholder="给你的游记起个名字吧"></el-input>
      </el-form-item>
      <el-form-item label="内容" prop="content">
        <el-input
          v-model="newMemory.content"
          type="textarea"
          :rows="6"
          placeholder="分享你的旅行故事..."
        ></el-input>
      </el-form-item>
      <el-form-item label="已选文件">
        <div class="preview-files">
          <div v-for="(file, index) in newMemory.files" :key="index" class="preview-item">
            <img v-if="file.type.startsWith('image/')" :src="file.url" class="preview-media">
            <video v-else-if="file.type.startsWith('video/')" :src="file.url" class="preview-media" controls></video>
            <!-- 可以添加移除文件的按钮 -->
          </div>
          <!-- 可以添加一个按钮继续添加文件 -->
          <el-button @click="handleShareMemoryClick" :icon="Plus" circle title="继续添加文件"></el-button>
        </div>
      </el-form-item>
    </el-form>
    <template #footer>
      <span class="dialog_up-footer">
        <el-button @click="postMemoryDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleMemorySubmit">发布</el-button>
      </span>
    </template>
  </el-dialog>
  
  
  
  
  
   </div> 
</template>

<script setup>
import { ref, onMounted, computed, reactive } from 'vue'
import { updateAvatar, updateEmail, updateUsername } from '@/api/user'
import { ElMessage, ElMessageBox } from 'element-plus'
import userCenterBack from '@/assets/usercenterback.jpg'  
import { useRouter } from 'vue-router'  
import { getCurrentUser, logout } from '@/api/auth' 
import defaultAvatar from '@/assets/belog.jpg';
import { format } from 'date-fns' 
 
const postMemoryDialogVisible = ref(false)
const newMemory = reactive({
  title: '',
  content: '',
  files: [], // 存储待上传的文件对象和预览 URL
  imageUrls: [], // 存储上传成功后的图片 URL
  videoUrls: []  // 存储上传成功后的视频 URL
})
const handleshareDiary = () => {
  // 创建一个隐藏的文件输入元素
  const input = document.createElement('input')
  input.type = 'file'
  // 根据 API 文档设置接受的文件类型
  input.accept = 'image/png, image/jpeg, image/jpg, image/gif, image/webp, video/mp4, video/webm, video/ogg, video/mov'
  input.multiple = true // 允许选择多个文件
  input.onchange = handleMemoryFilesSelected
  input.click() 
}
 
const handleMemoryFilesSelected = (event) => {
  const files = event.target.files
  if (!files || files.length === 0) {
    return
  }
 
  newMemory.files = []
  newMemory.imageUrls = []
  newMemory.videoUrls = []
 
  for (let i = 0; i < files.length; i++) {
    const file = files[i]
    const reader = new FileReader()
    reader.onload = (e) => {
      newMemory.files.push({
        raw: file, // 保留原始 File 对象用于上传
        url: e.target.result, // 用于预览
        type: file.type // 文件类型
      })
    }
    reader.readAsDataURL(file)
  }

  // 打开游记发布对话框
  postMemoryDialogVisible.value = true
}

// --- 新增：处理游记发布提交 ---
// const handleMemorySubmit = async () => {
//   if (!newMemory.title || !newMemory.content) {
//     ElMessage.warning('请输入标题和内容')
//     return
//   }
//   console.log('准备提交的游记数据:', {
//     title: newMemory.title,
//     content: newMemory.content,
//     files: newMemory.files // 这里是待上传的文件
//   })

//   ElMessage.info('发布功能开发中，请在控制台查看数据') 
// }
const diaryList = ref([
  {
    id: 1,
    title: '云南大理古城漫游',
    content: '这次的大理之行让我深深着迷...',
    author: {
      username: '旅行达人',
      avatar: require('@/assets/belog.jpg')
    },
    createTime: Date.now() - 86400000 * 2,
    images: [
      require('@/assets/dali1.webp'),
      require('@/assets/dali2.webp')
    ],
    commentsCount: 24,
    likes: 156
  },
  // 更多模拟数据...
])
const handlePostClick = () => {
  // 清空可能残留的数据
  newMemory.title = ''
  newMemory.content = ''
  newMemory.files = []
  newMemory.imageUrls = []
  newMemory.videoUrls = []
  // 打开对话框
  postMemoryDialogVisible.value = true
}
 
const formatDate = (timestamp) => {
  return format(new Date(timestamp), 'yyyy-MM-dd HH:mm')
}

// 查看详情
const handleViewClick = (diary) => {
  router.push(`/diary/detail/${diary.id}`)
}
 



const editProfileDialogVisible = ref(false)
const editForm = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: '',
  avatar: null,
  avatarUrl: ''
})

const handleEditProfile = () => {
  // 初始化表单数据
  editForm.username = userInfo.value.username
  editForm.email = userInfo.value.email
  editForm.password = ''
  editForm.confirmPassword = ''
  editForm.avatar = null
  editForm.avatarUrl = avatarUrl.value
  editProfileDialogVisible.value = true
}

// 头像选择预览
const beforeAvatarUpload = (file) => {
  const reader = new FileReader()
  reader.onload = (e) => {
    editForm.avatarUrl = e.target.result
    editForm.avatar = file
  }
  reader.readAsDataURL(file)
  // 阻止 el-upload 自动上传
  return false
}

const submitEditProfile = async () => {
  if (!editForm.username || !editForm.email) {
    ElMessage.warning('用户名和邮箱不能为空')
    return
  }
  if (editForm.password && editForm.password !== editForm.confirmPassword) {
    ElMessage.warning('两次输入的密码不一致')
    return
  }
  // 头像上传
  if (editForm.avatar) {
    const formData = new FormData()
    formData.append('user_id', userInfo.value.id)
    formData.append('avatar', editForm.avatar)
    const res = await updateAvatar(formData)
    if (res.code === 0 && res.data && res.data.avatar_url) {
      userInfo.value.avatar = res.data.avatar_url
      ElMessage.success('头像更新成功')
    } else {
      ElMessage.error(res.message || '头像更新失败')
      return
    }
  }
  // 用户名和邮箱
  if (editForm.username !== userInfo.value.username) {
    const res = await updateUsername({
      user_id: userInfo.value.id,
      new_username: editForm.username,
      password: editForm.password // 用新密码或原密码
    })
    if (res.code === 0) {
      userInfo.value.username = editForm.username
      ElMessage.success('用户名更新成功')
    } else {
      ElMessage.error(res.message || '用户名更新失败')
      return
    }
  }
  if (editForm.email !== userInfo.value.email) {
    const res = await updateEmail({
      user_id: userInfo.value.id,
      new_email: editForm.email,
      password: editForm.password
    })
    if (res.code === 0) {
      userInfo.value.email = editForm.email
      ElMessage.success('邮箱更新成功')
    } else {
      ElMessage.error(res.message || '邮箱更新失败')
      return
    }
  }
  // 密码单独处理（如有接口）
  // 关闭弹窗
  editProfileDialogVisible.value = false
}









const router = useRouter()
const userInfo = ref({
  username: '',
  email: '',
  avatar: null,
  id: null
}) 
const loadUserData = async () => {
  const localUser = localStorage.getItem('currentUser')
  if (localUser) {
    try {
      const parsed = JSON.parse(localUser)
      // 方法一：直接替换整个对象
      userInfo.value = {
        username: parsed.username,
        email: parsed.email,
        avatar: parsed.avatar,
        id: parsed.id
      }
    } catch (e) {
      console.error('解析 localStorage 失败:', e)
    }
  }

  try {
    const response = await getCurrentUser()
    console.log('API响应:', response)
    
    if (response.status === 'success' && response.user) {
      // 方法二：合并更新
      Object.assign(userInfo.value, {
        username: response.user.username,
        email: response.user.email,
        avatar: response.user.avatar,
        id: response.user.user_id // 注意字段名
      })
    }
  } catch (error) {
    console.error('获取用户信息失败:', error)
  }
}

onMounted(() => {
  loadUserData().then(() => {
    console.log('最终 userInfo:', userInfo.value) // 此时应有值
  })
})
console.log(11) 
const backendBaseUrl = 'http://localhost:5000'; 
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
  const avatarPath = userInfo.value.avatar;
  return getFullAvatarUrl(avatarPath);
});
console.log(22)
console.log(avatarUrl)
const activeTab = ref('favorites') 

const favorites = ref([]) // 初始直接用模拟数据
const loadingFavorites = ref(false)  
async function fetchFavorites() {
  if (!userInfo.value.id) return
  loadingFavorites.value = true
  try {
    const res = await fetch(`http://localhost:5000/api/favorites/list/${userInfo.value.id}`)
    const data = await res.json()
    if (data.code === 0 && data.data && data.data.favorites) {
      favorites.value = data.data.favorites
    } else {
      favorites.value = []
    }
  } catch (e) {
    favorites.value = []
  } finally {
    loadingFavorites.value = false
  }
}
function handleFavoritesClick() {
  fetchFavorites()
} 

 
const handleAvatarClick = () => {  
  // 创建文件输入元素
  const input = document.createElement('input')
  input.type = 'file'
  input.accept = 'image/*'
  input.style.display = 'none'
  
  // 一次性处理函数
  const handleFileSelect = (event) => {
    // 确保有文件被选择
    if (event.target.files && event.target.files.length > 0) {
      handleAvatarChange(event)
    }
    // 清理
    document.body.removeChild(input)
    input.removeEventListener('change', handleFileSelect)
  }
  
  // 添加事件监听
  input.addEventListener('change', handleFileSelect)
  
  // 添加到DOM并触发点击
  document.body.appendChild(input)
  input.click()
}

const handleAvatarChange = async (event) => { 
  if (!event.target?.files?.length) {
    console.log("没有选择文件")
    return
  }
  console.log("vue中的函数失败1")
  const file = event.target.files[0]
  if (!file) {
      console.log("No file selected."); // 新增日志
      return;
  }
  if (!userInfo.value.id) {
      ElMessage.error('无法获取用户ID，请重新登录');
      console.error('User ID is missing in userInfo');
      return;
  } 
  console.log("Preparing FormData for avatar update:");
  console.log("User ID:", userInfo.value.id);
  console.log("File Name:", file.name);
  console.log("File Size:", file.size);
  console.log("File Type:", file.type);
  // --- 新增结束 ---
  
  try {
    console.log("vue中的函数失败2")
    const formData = new FormData();
    formData.append('user_id', userInfo.value.id);
    formData.append('avatar', file);

    // --- 新增：尝试记录 FormData 内容 (部分浏览器支持) ---
    console.log("FormData entries:");
    for (let [key, value] of formData.entries()) {
        // 注意：对于文件，这里可能只打印出 File 对象信息，而不是内容
        console.log(`  ${key}:`, value);
    }
    // --- 新增结束 ---

    console.log("Calling updateAvatar API..."); // 新增日志
    const response = await updateAvatar(formData);
    console.log("updateAvatar API response:", response); // 新增日志

    // --- 修改：根据实际响应结构更新头像 ---
    // 假设后端成功响应结构为 { code: 0, data: { avatar_url: '...' } }
    if (response && response.code === 0 && response.data && response.data.avatar_url) {
      const newAvatarPath = response.data.avatar_url; // 获取新的相对路径
      userInfo.value.avatar = newAvatarPath; // 更新 userInfo
      ElMessage.success('头像更新成功');

      // 更新 localStorage (确保结构一致)
      const currentUser = JSON.parse(localStorage.getItem('currentUser') || '{}');
      if (currentUser.id === userInfo.value.id) {
          currentUser.avatar = newAvatarPath; // 使用相同的路径更新
          localStorage.setItem('currentUser', JSON.stringify(currentUser));
      }
    } else {
      // 处理后端返回的错误或非预期结构
      console.error('头像更新失败，响应:', response);
      // --- 修改：优先显示后端返回的 message ---
      ElMessage.error(response?.message || '头像更新失败：服务器响应异常');
    }
    // --- 修改结束 ---

  } catch (error) {
    console.log("vue中的函数失败 - Error caught:", error); // 记录捕获的原始错误对象
    // --- 新增：记录更详细的错误信息 ---
    if (error.response) {
        // 请求已发出，服务器用状态码响应（非 2xx）
        console.error("Error Response Data:", error.response.data); // 后端返回的具体错误信息可能在这里
        console.error("Error Response Status:", error.response.status);
        console.error("Error Response Headers:", error.response.headers);
        // 尝试显示后端返回的错误消息
        const backendMessage = error.response.data?.message || error.response.data?.error || '服务器响应错误';
        ElMessage.error(`头像更新失败: ${backendMessage} (状态码: ${error.response.status})`);
    } else if (error.request) {
        // 请求已发出，但没有收到响应
        console.error("Error Request:", error.request);
        ElMessage.error('头像更新失败：服务器无响应');
    } else {
        // 设置请求时触发了错误
        console.error('Error Message:', error.message);
        ElMessage.error(error.message || '头像更新失败：请求设置错误');
    }
    // --- 新增结束 ---
  }
}

const handleUsernameClick = async () => {
  try {
    const { value: formData } = await ElMessageBox.prompt('请输入新的用户名和密码', '更新用户名', {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      inputPattern: /\S+/,
      inputErrorMessage: '用户名不能为空',
      inputType: 'text',
      showClose: false,
      inputPlaceholder: '新用户名',
    })
    
    if (formData) {
      const { value: password } = await ElMessageBox.prompt('请输入密码确认', '密码验证', {
        confirmButtonText: '确认',
        cancelButtonText: '取消',
        inputType: 'password',
        showClose: false,
      })
      
      const response = await updateUsername({
        user_id: userInfo.value.id,
        new_username: formData,
        password: password
      })
      
      if (response.code === 0) {
        userInfo.value.username = formData
        ElMessage.success('用户名更新成功')
      }
    }
  } catch (error) { 
    // if (error !== 'cancel') {
    //   ElMessage.error('用户名更新失败')
    // }
  }
}

const handleEmailClick = async () => {
  try {
    const { value: formData } = await ElMessageBox.prompt('请输入新的邮箱地址', '更新邮箱', {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      inputPattern: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
      inputErrorMessage: '请输入有效的邮箱地址',
      inputType: 'email',
      showClose: false,
      inputPlaceholder: '新邮箱地址',
    })
    
    if (formData) {
      const { value: password } = await ElMessageBox.prompt('请输入密码确认', '密码验证', {
        confirmButtonText: '确认',
        cancelButtonText: '取消',
        inputType: 'password',
        showClose: false,
      })
      
      const response = await updateEmail({
        user_id: userInfo.value.id,
        new_email: formData,
        password: password
      })
      
      if (response.code === 0) {
        userInfo.value.email = formData
        ElMessage.success('邮箱更新成功')
      }
    }
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('邮箱更新失败')
    }
  }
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
.shoucang{
  background-color:transparent;
  border-color:transparent; 
  color: #000;
}
.memory-corner {
  position: fixed;
  right: 20px;
  bottom: 100px;
  padding: 12px 18px;
  background-color: rgba(255, 255, 255, 0.9);
  border: 1px solid #ebeef5;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  font-size: 14px;
  color: #606266;
  font-style: italic;
  transform: rotate(-5deg);
  transition: all 0.3s ease;
}

.memory-corner:hover {
  transform: rotate(0deg) scale(1.05);
  background-color: rgba(255, 255, 255, 1);
  box-shadow: 0 4px 16px 0 rgba(0, 0, 0, 0.15);
}
.avatar-wrapper {
  position: relative;
  display: inline-block;
} 
:deep(.el-card) {
  border-radius: 0 !important;
  border: none !important;
}

:deep(.el-card__body) {
  padding: 20px !important;
}
.page-container {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  margin-top: 60px;
  overflow-y: auto; /* 允许垂直滚动 */
  overflow-x: hidden; /* 禁止水平滚动 */
}

.user-card,
.diary-container {
  width: 100vw;
  margin: 0;
  padding: 0;
}
.custom-tab-label {
  font-size: 50px;
  font-weight: bold;
  color: #000000;
} 
.diary-container {
  width: 100%;
  margin: -4px 0 0; /* 轻微重叠实现无缝衔接 */
  padding: 0;
  position: relative;
}
.diary-container::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 20px;
  background: linear-gradient(to bottom, 
    rgba(255,255,255,0) 0%,
    rgba(255,255,255,1) 100%);
} 
.background-layer {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: url('@/assets/usercenterdiary.png');
  background-size: cover;
  background-position: center;
  filter: blur(8px);
  z-index: 0;  
} 
.content-card {
  position: relative; /* 建立新层叠上下文 */
  z-index: 1; /* 确保在背景上方 */
  background: transparent !important; /* 完全透明 */
  border: none !important;
  box-shadow: none !important;
  min-height: 800px;
} 
.content-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.1); /* 可调节透明度 */
  z-index: -1; /* 在内容文字下方 */
}
.custom-tab-label {
  font-size: 30px; /* 调整为更合理的尺寸 */
  font-weight: bold;
  color: #000;
} 
.user-background-area {
  position: relative;
  overflow: hidden;
  z-index: 0; /* 创建层叠上下文 */
}

.user-background-area::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%; /* ✅ 让它和容器一样高，避免高度问题 */
  background-image: url('@/assets/usercenterdiary.png');
  background-size: cover;
  background-position: top center;
  filter: blur(10px); /* ✅ 虚化 */
  z-index: -1; /* ✅ 放到内容后面 */
  pointer-events: none; /* ✅ 避免遮挡交互 */
}
.avatar-wrapper {
  position: relative;
  display: inline-block;
  margin-right: 16px; /* 确保有足够空间 */
}

.avatar-uploader .avatar {
  width: 80px;
  height: 80px;
  display: block;
  border-radius: 50%;
  object-fit: cover;
  margin-bottom: 10px;
}
.avatar-uploader-icon {
  font-size: 32px;
  color: #8c939d;
  width: 80px;
  height: 80px;
  line-height: 80px;
  text-align: center;
  border: 1px dashed #d9d9d9;
  border-radius: 50%;
  cursor: pointer;
}


.add-icon {
  /* 缩小圆圈 */
  width: 30px;  /* 原40px */
  height: 30px; /* 原40px */
  
  /* 调整透明度 */
  background-color: rgba(64, 158, 255, 0.5); /* 原#409EFF */
  
  /* 保持加号居中 */
  display: flex;
  align-items: center;
  justify-content: center;
  
  /* 其他原有样式 */
  position: absolute;
  bottom: 0;
  right: 0;
  border-radius: 50%;
  cursor: pointer;
  border: 3px solid white;
  box-shadow: 0 0 6px rgba(0, 0, 0, 0.15);
  transition: transform 0.2s;
}

.add-icon:hover {
  transform: scale(1.1);
  background-color: rgba(64, 158, 255, 0.7); /* 悬停时稍加深 */
}

.add-icon svg {
  width: 20px;
  height: 20px;
  fill: white;
} 
.user-basic h2 {
  margin: 0;
  font-size: 24px;
}

.user-basic p {
  margin-top: 8px; /* 增加一些顶部间距 */
  font-size: 14px;
  color: whight;
}

.user-basic .email-placeholder {
  margin-top: 12px;
  height: 20px; /* 占位高度 */
  color: black; /* 不显示文字 */
} 
.user-center {
  max-width: 1200px;
  margin: 20px auto;
  padding: 0 20px;
}

.user-card {
  background-image: url('@/assets/usercenterback.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  position: relative;
  color: white;  
}

.user-info-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
}
 
.user-left el-avatar {
  margin-right: 16px;
}

.user-left {
  display: flex;
  align-items: center;
  gap: 24px;  
} 

.user-right {
  display: flex;
  gap: 40px;
}

.stat-item {
  text-align: center;
}

.stat-item h3 {
  margin: 0;
  font-size: 20px;
  color: black;
}

.stat-item p {
  margin: 4px 0 0;
  font-size: 14px;
  color: black;
}

.user-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 30px 20px;
}

.user-avatar {
  border: 3px solid #fff;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  margin-bottom: 12px;
}

.user-info-text h2 {
  margin: 0;
  font-size: 20px;
  font-weight: bold;
  color: #333;
}

.user-info-text p {
  margin: 4px 0 12px;
  font-size: 14px;
  color: #888;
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
  justify-content: flex-end;   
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
  color: black;
}  
.stat-item p {
  margin: 5px 0 0;
  color:black #666;
} 
.user-content {
  min-height: 300px;
  background-image: url('@/assets/usercenterdiary.png');
  background-color: #ffffff !important;
}
.user-card,
.user-content {
  box-shadow: none !important;
  border: none !important;
} 
.empty-content {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 200px;
}
.xhs-button {
  border-radius: 20px;
  font-size: 16px;
  padding: 10px 20px;
  font-weight: 500;
  backdrop-filter: blur(5px);
  transition: all 0.3s ease;
}  
.xhs-button.primary {
  background-color: rgba(64, 158, 255, 0.2);  
  border: 1px solid #409EFF;
} 
.xhs-button.danger {
  background-color: rgba(255, 255, 255, 0.3); 
  color: #409EFF;
  border: 1px solid #409EFF;
}
.xhs-button:hover {
  opacity: 0.85;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}




.preview-files {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 10px;
  align-items: center; /* 垂直居中对齐预览项和添加按钮 */
}

.preview-item {
  position: relative;
}

.preview-media {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 4px;
  border: 1px solid #eee;
}

.dialog_up-footer {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
}
.diary-list {
  margin-bottom: 2rem;
}

.diary-card {
  margin-bottom: 1.5rem;
  background-color: transparent !important; /* 背景透明 */
  box-shadow: none; /* 可选：去掉阴影 */
  border: none; /* 可选：去掉边框 */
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
  justify-content: flex-start;
  align-items: flex-start;
}

.diary-stats {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  color: #666;
}

.stats-row {
  display: flex;
  align-items: center;
  gap: 1rem;
}

/* 对齐“详情”按钮到 Message 图标的位置 */
.detail {
  margin-left: 0; /* 默认左对齐 */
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
.detail{
  background-color:transparent;
  border-color:transparent; 
  color: #666;
  margin-left: -18px;
  font-size: 20px;
}




</style> 