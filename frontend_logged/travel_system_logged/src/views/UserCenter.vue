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
        <h3>{{ userStats.favorites || 0 }}</h3>
        <p>收藏</p>
      </div>
      <div class="stat-item">
        <h3>{{ userStats.comments || 0 }}</h3>
        <p>评论</p>
      </div>
      <div class="stat-item">
        <h3>{{ userStats.likes || 0 }}</h3>
        <p>点赞</p>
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
      <el-tabs v-model="activeTab" class="user-tabs">
        <!-- 我的日记标签页 -->
        <el-tab-pane name="diaries">
          <template #label>
            <div class="tab-label">
              <el-icon><Document /></el-icon>
              <span>我的日记</span>
            </div>
          </template>
          <!-- 日记内容区域 -->
          <div class="diary-list-or-empty" v-if="userInfo.id">
            <!-- 加载状态 -->
            <div v-if="loadingDiaries" class="loading-container">
              <el-skeleton :rows="3" animated />
              <el-skeleton :rows="3" animated />
            </div>

            <!-- 有数据时显示列表 -->
            <template v-else-if="diaryList && diaryList.length">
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

                      <div class="diary-media" v-if="diary.images && diary.images.length">
                        <img
                          v-for="(img, index) in diary.images"
                          :key="index"
                          :src="getFullImageUrl(img)"
                          class="diary-image"
                          @error="handleImageError"
                        >
                      </div>

                      <div class="diary-media" v-if="diary.video">
                        <video
                          controls
                          class="diary-video"
                          :src="diary.video"
                          @error="handleVideoError"
                        ></video>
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

            <!-- 无数据时显示空状态 -->
            <template v-else>
              <div class="empty-state">
                <el-empty description="暂无游记，快来发布第一条吧！">
                  <template #default>
                    <div class="debug-actions">
                      <el-button type="primary" @click="handleAddDiary">
                        <el-icon><Plus /></el-icon> 发布游记
                      </el-button>
                      <el-button type="info" @click="testFetchDiaries">
                        <el-icon><Refresh /></el-icon> 测试API
                      </el-button>
                    </div>
                  </template>
                </el-empty>
              </div>
            </template>
          </div>
        </el-tab-pane>

        <!-- 我的收藏标签页 -->
        <el-tab-pane name="favorites">
          <template #label>
            <div class="tab-label">
              <el-icon><Star /></el-icon>
              <span>我的收藏</span>
            </div>
          </template>
          <!-- 收藏内容区域 -->
          <div class="favorites-list-or-empty">
            <template v-if="favorites.length > 0">
              <el-row :gutter="20">
                <el-col :span="24" v-for="item in favorites" :key="item.article_id || item.location_id">
                  <el-card class="favorite-card">
                    <div class="favorite-header">
                      <h3 class="favorite-title">{{ item.title }}</h3>
                      <span class="favorite-date">收藏于: {{ formatDate(item.favorited_at || Date.now()) }}</span>
                    </div>
                    <div class="favorite-content">
                      <p class="favorite-excerpt">{{ item.content ? item.content.substring(0, 150) + '...' : '暂无内容描述' }}</p>
                    </div>
                    <div class="favorite-footer">
                      <el-button type="primary" size="small" @click="viewFavoriteDetail(item)">查看详情</el-button>
                      <el-button type="danger" size="small" @click="removeFavorite(item)">取消收藏</el-button>
                    </div>
                  </el-card>
                </el-col>
              </el-row>
            </template>
            <template v-else>
              <div class="empty-state">
                <el-empty description="暂无收藏内容">
                  <template #default>
                    <el-button type="primary" @click="goToRecommend">
                      <el-icon><Location /></el-icon> 去发现更多精彩内容
                    </el-button>
                  </template>
                </el-empty>
              </div>
            </template>
          </div>
        </el-tab-pane>

        <!-- 我的评论标签页 -->
        <el-tab-pane name="comments">
          <template #label>
            <div class="tab-label">
              <el-icon><ChatDotRound /></el-icon>
              <span>我的评论</span>
            </div>
          </template>
          <!-- 评论内容区域 -->
          <div class="comments-list-or-empty">
            <template v-if="comments.length > 0">
              <el-timeline>
                <el-timeline-item
                  v-for="comment in comments"
                  :key="comment.id"
                  :timestamp="formatDate(comment.created_at || Date.now())"
                  placement="top"
                >
                  <el-card class="comment-card">
                    <div class="comment-header">
                      <h4>评论于: {{ comment.article_title || comment.location_name || '未知内容' }}</h4>
                    </div>
                    <div class="comment-content">
                      <p>{{ comment.content }}</p>
                    </div>
                    <div class="comment-footer">
                      <el-button type="text" @click="viewCommentDetail(comment)">查看原文</el-button>
                    </div>
                  </el-card>
                </el-timeline-item>
              </el-timeline>
            </template>
            <template v-else>
              <div class="empty-state">
                <el-empty description="暂无评论记录">
                  <template #default>
                    <el-button type="primary" @click="goToRecommend">
                      <el-icon><Location /></el-icon> 去发现更多精彩内容
                    </el-button>
                  </template>
                </el-empty>
              </div>
            </template>
          </div>
        </el-tab-pane>

        <!-- 我的点赞标签页 -->
        <el-tab-pane name="likes">
          <template #label>
            <div class="tab-label">
              <el-icon><ThumbsUp /></el-icon>
              <span>我的点赞</span>
            </div>
          </template>
          <!-- 点赞内容区域 -->
          <div class="likes-list-or-empty">
            <template v-if="likes.length > 0">
              <el-row :gutter="20">
                <el-col :span="24" v-for="item in likes" :key="item.id">
                  <el-card class="like-card">
                    <div class="like-header">
                      <h3 class="like-title">{{ item.title }}</h3>
                      <span class="like-date">点赞于: {{ formatDate(item.liked_at || Date.now()) }}</span>
                    </div>
                    <div class="like-content">
                      <p class="like-excerpt">{{ item.content ? item.content.substring(0, 150) + '...' : '暂无内容描述' }}</p>
                    </div>
                    <div class="like-footer">
                      <el-button type="primary" size="small" @click="viewLikeDetail(item)">查看详情</el-button>
                    </div>
                  </el-card>
                </el-col>
              </el-row>
            </template>
            <template v-else>
              <div class="empty-state">
                <el-empty description="暂无点赞记录">
                  <template #default>
                    <el-button type="primary" @click="goToRecommend">
                      <el-icon><Location /></el-icon> 去发现更多精彩内容
                    </el-button>
                  </template>
                </el-empty>
              </div>
            </template>
          </div>
        </el-tab-pane>
      </el-tabs>

      <!-- 发布旅游日记按钮 - 只在"我的日记"标签页显示 -->
      <div class="global-diary-actions" v-if="activeTab === 'diaries'">
        <el-button type="primary" @click="handleAddDiary" class="add-diary-btn">
          <el-icon><Plus /></el-icon> 发布旅游日记
        </el-button>
      </div>

      <!-- 留下美好瞬间功能 - 只在"我的日记"标签页显示 -->
      <div @click="handleshareDiary" class="memory-corner" v-if="activeTab === 'diaries'">
        <span>留下美好瞬间...</span>
      </div>

      <!-- 发布旅游日记对话框 -->
      <el-dialog
        v-model="diaryDialogVisible"
        title="发布旅游日记"
        width="800px"
        destroy-on-close
      >
        <el-form
          :model="newDiary"
          label-width="100px"
          :rules="diaryRules"
          ref="diaryFormRef"
          status-icon
        >
          <el-form-item label="标题" prop="title">
            <el-input
              v-model="newDiary.title"
              placeholder="请输入游记标题"
              maxlength="50"
              show-word-limit
            ></el-input>
          </el-form-item>

          <el-form-item label="旅行地点" prop="location">
            <el-select
              v-model="newDiary.location"
              placeholder="请选择旅行地点"
              filterable
              allow-create
              default-first-option
              style="width: 100%"
            >
              <el-option
                v-for="item in locationOptions"
                :key="item.value"
                :label="item.label"
                :value="item.value"
              ></el-option>
            </el-select>
          </el-form-item>

          <el-form-item label="内容" prop="content">
            <el-input
              v-model="newDiary.content"
              type="textarea"
              placeholder="请输入游记内容，分享您的旅行体验、感受和建议..."
              :rows="8"
              maxlength="5000"
              show-word-limit
            ></el-input>
          </el-form-item>

          <el-form-item label="图片上传">
            <el-upload
              class="diary-uploader"
              action="#"
              list-type="picture-card"
              :auto-upload="false"
              :on-change="handleImageUpload"
              :on-remove="handleImageRemove"
              :limit="9"
              multiple
              accept="image/*"
            >
              <template #default>
                <el-icon><Plus /></el-icon>
                <div class="el-upload__text">点击上传图片</div>
              </template>
              <template #file="{ file }">
                <div class="upload-item">
                  <img class="upload-image" :src="file.url" alt="预览图" />
                  <div class="upload-actions">
                    <el-icon class="delete-icon" @click.stop="handleImageRemove(file)"><Delete /></el-icon>
                  </div>
                </div>
              </template>
            </el-upload>
            <div class="upload-tip">
              <el-icon><InfoFilled /></el-icon>
              <span>最多上传9张图片，每张不超过5MB，支持jpg、png、gif格式</span>
            </div>
          </el-form-item>

          <el-form-item label="视频上传">
            <div class="video-upload-container">
              <div class="video-upload-button" @click="triggerVideoUpload">
                <el-icon><VideoCamera /></el-icon>
                <span>点击上传视频</span>
              </div>

              <input
                type="file"
                ref="videoInput"
                style="display: none"
                accept="video/mp4,video/webm,video/ogg"
                @change="handleVideoUpload"
              />

              <div v-if="newDiary.video" class="video-preview">
                <video
                  controls
                  class="preview-video"
                  :src="newDiary.videoUrl"
                ></video>
                <div class="video-actions">
                  <el-button type="danger" size="small" @click="removeVideo">
                    <el-icon><Delete /></el-icon> 移除视频
                  </el-button>
                </div>
              </div>
            </div>
            <div class="upload-tip">
              <el-icon><InfoFilled /></el-icon>
              <span>支持上传一个视频，大小不超过50MB，支持mp4、webm、ogg格式</span>
            </div>
          </el-form-item>
        </el-form>

        <template #footer>
          <span class="dialog-footer">
            <el-button @click="diaryDialogVisible = false">取消</el-button>
            <el-button type="primary" @click="handleDiarySubmit" :loading="submittingDiary">发布日记</el-button>
          </span>
        </template>
      </el-dialog>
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
import { ref, onMounted, computed, reactive, watch } from 'vue'
import { updateAvatar, updateEmail, updateUsername } from '@/api/user'
import { ElMessage, ElMessageBox } from 'element-plus'
import userCenterBack from '@/assets/usercenterback.jpg'
import { useRouter } from 'vue-router'
import { getCurrentUser, logout } from '@/api/auth'
import defaultAvatar from '@/assets/belog.jpg';
import { format } from 'date-fns'
import { Document, Star, ChatDotRound, ThumbsUp, Location, Message, Plus, Delete, InfoFilled, VideoCamera, Refresh } from '@element-plus/icons-vue'
import axios from 'axios'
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
const diaryList = ref([])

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
  console.log('开始加载用户数据')

  // 尝试从localStorage获取用户ID
  const userId = localStorage.getItem('userId')
  console.log('从localStorage获取的userId:', userId)

  // 尝试从localStorage获取完整用户信息
  const localUser = localStorage.getItem('currentUser')
  if (localUser) {
    try {
      const parsed = JSON.parse(localUser)
      console.log('从localStorage获取的用户信息:', parsed)

      // 方法一：直接替换整个对象
      userInfo.value = {
        username: parsed.username,
        email: parsed.email,
        avatar: parsed.avatar,
        id: parsed.id || parsed.user_id || userId // 尝试多种可能的ID字段
      }

      console.log('从localStorage更新后的userInfo:', userInfo.value)
    } catch (e) {
      console.error('解析 localStorage 失败:', e)
    }
  }

  // 如果userInfo中没有id，但有userId，则使用userId
  if (!userInfo.value.id && userId) {
    userInfo.value.id = userId
    console.log('使用localStorage.userId更新userInfo.id:', userInfo.value.id)
  }

  // 尝试从API获取最新用户信息
  try {
    console.log('尝试从API获取用户信息')
    const response = await getCurrentUser()
    console.log('API响应:', response)

    if (response.status === 'success' && response.user) {
      // 方法二：合并更新
      Object.assign(userInfo.value, {
        username: response.user.username,
        email: response.user.email,
        avatar: response.user.avatar,
        id: response.user.user_id || response.user.id // 注意字段名可能是user_id或id
      })

      console.log('从API更新后的userInfo:', userInfo.value)

      // 更新localStorage中的用户信息
      localStorage.setItem('currentUser', JSON.stringify(userInfo.value))
      if (userInfo.value.id) {
        localStorage.setItem('userId', userInfo.value.id)
      }
    }
  } catch (error) {
    console.error('获取用户信息失败:', error)
  }

  // 最终检查
  if (!userInfo.value.id) {
    console.warn('警告：用户ID仍然为空！')
  } else {
    console.log('最终用户ID:', userInfo.value.id)
  }
}

onMounted(async () => {
  try {
    await loadUserData()
    console.log('最终 userInfo:', userInfo.value) // 此时应有值

    // 确保用户ID已加载
    if (!userInfo.value.id) {
      console.log('尝试从localStorage获取用户ID');
      const userId = localStorage.getItem('userId');
      const currentUser = localStorage.getItem('currentUser');

      if (userId) {
        userInfo.value.id = userId;
        console.log('从localStorage.userId获取到ID:', userId);
      } else if (currentUser) {
        try {
          const parsed = JSON.parse(currentUser);
          if (parsed.id) {
            userInfo.value.id = parsed.id;
            console.log('从localStorage.currentUser获取到ID:', parsed.id);
          }
        } catch (e) {
          console.error('解析currentUser失败:', e);
        }
      }
    }

    console.log('最终确认用户ID:', userInfo.value.id);

    // 加载初始数据
    if (userInfo.value.id) {
      console.log('开始加载用户数据');
      // 立即加载日记数据，不等待标签页切换
      await fetchDiaries(); // 加载用户日记
      fetchFavorites();
      fetchComments();
      fetchLikes();
      fetchLocations(); // 加载地点列表
    } else {
      console.error('无法获取用户ID，无法加载数据');
      ElMessage.error('无法获取用户信息，请重新登录');
    }
  } catch (error) {
    console.error('加载用户数据失败:', error);
  }
})
console.log(11)
const backendBaseUrl = 'http://localhost:5000';

// 处理头像URL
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

// 处理图片和视频URL
function getFullImageUrl(url) {
  if (!url) return '';
  if (typeof url === 'string') {
    // 如果是相对路径，添加服务器基础URL
    if (url.startsWith('/uploads/')) {
      return backendBaseUrl + url;
    }
    // 如果已经是完整URL或数据URL，直接返回
    if (
      url.startsWith('http://') ||
      url.startsWith('https://') ||
      url.startsWith('data:')
    ) {
      return url;
    }
    // 其他情况，尝试添加基础URL
    if (!url.startsWith('/')) {
      return backendBaseUrl + '/' + url;
    }
    return backendBaseUrl + url;
  }
  return url;
}

const avatarUrl = computed(() => {
  const avatarPath = userInfo.value.avatar;
  return getFullAvatarUrl(avatarPath);
});
console.log(22)
console.log(avatarUrl)
// 用户统计数据
const userStats = reactive({
  favorites: 0,
  comments: 0,
  likes: 0
})

// 标签页状态
const activeTab = ref('diaries')

// 收藏数据
const favorites = ref([])
const loadingFavorites = ref(false)
async function fetchFavorites() {
  if (!userInfo.value.id) return
  loadingFavorites.value = true
  try {
    const res = await fetch(`http://localhost:5000/api/favorites/list/${userInfo.value.id}`)
    const data = await res.json()
    if (data.code === 0 && data.data && data.data.favorites) {
      favorites.value = data.data.favorites
      userStats.favorites = favorites.value.length
    } else {
      favorites.value = []
    }
  } catch (e) {
    console.error('获取收藏失败:', e)
    favorites.value = []
  } finally {
    loadingFavorites.value = false
  }
}

// 评论数据
const comments = ref([])
const loadingComments = ref(false)
async function fetchComments() {
  if (!userInfo.value.id) return
  loadingComments.value = true
  try {
    const res = await fetch(`http://localhost:5000/api/comments/user/${userInfo.value.id}`)
    const data = await res.json()
    if (data.code === 0 && data.data && data.data.comments) {
      comments.value = data.data.comments
      userStats.comments = comments.value.length
    } else {
      comments.value = []
    }
  } catch (e) {
    console.error('获取评论失败:', e)
    comments.value = []
  } finally {
    loadingComments.value = false
  }
}

// 点赞数据
const likes = ref([])
const loadingLikes = ref(false)
async function fetchLikes() {
  if (!userInfo.value.id) return
  loadingLikes.value = true
  try {
    const res = await fetch(`http://localhost:5000/api/likes/user/${userInfo.value.id}`)
    const data = await res.json()
    if (data.code === 0 && data.data && data.data.likes) {
      likes.value = data.data.likes
      userStats.likes = likes.value.length
    } else {
      likes.value = []
    }
  } catch (e) {
    console.error('获取点赞失败:', e)
    likes.value = []
  } finally {
    loadingLikes.value = false
  }
}

// 加载用户日记列表
const loadingDiaries = ref(false)
async function fetchDiaries() {
  if (!userInfo.value.id) {
    console.error('无法获取用户ID，fetchDiaries终止');
    return;
  }

  loadingDiaries.value = true;
  console.log('开始获取用户日记列表，用户ID:', userInfo.value.id);

  try {
    // 使用axios进行请求，便于调试
    const response = await axios.get(`http://localhost:5000/api/articles/user/${userInfo.value.id}`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token') || localStorage.getItem('authToken')}`
      }
    });

    console.log('API响应完整数据:', response);

    // 获取响应数据
    const data = response.data;
    console.log('获取到的日记数据:', data);

    // 清空现有列表
    diaryList.value = [];

    if (data.code === 0) {
      // 直接使用data.data作为文章数组
      const articles = Array.isArray(data.data) ? data.data : [];
      console.log('解析后的文章数组:', articles);

      if (articles.length > 0) {
        console.log(`找到${articles.length}篇文章`);

        // 处理每篇日记
        articles.forEach(article => {
          console.log('处理文章:', article);

          // 确保所有必要的字段都存在
          const diaryItem = {
            id: article.article_id,
            title: article.title || '无标题',
            content: article.content || '无内容',
            createTime: article.created_at ? new Date(article.created_at).getTime() : Date.now(),
            images: article.image_url ? [getFullImageUrl(article.image_url)] : [],
            video: article.video_url ? getFullImageUrl(article.video_url) : null,
            commentsCount: article.comments_count || 0,
            likes: article.likes_count || 0
          };

          console.log('创建的日记项:', diaryItem);
          diaryList.value.push(diaryItem);
        });

        console.log('处理后的日记列表:', diaryList.value);
      } else {
        console.log('未找到文章');
      }
    } else {
      console.warn('API返回错误:', data.message);
      ElMessage.warning(`获取日记列表失败: ${data.message || '未知错误'}`);
    }
  } catch (error) {
    console.error('获取日记列表异常:', error);

    // 详细记录错误信息
    if (error.response) {
      console.error('错误响应:', error.response.data);
      console.error('错误状态码:', error.response.status);
      ElMessage.error(`获取日记失败: ${error.response.data?.message || '服务器错误'} (${error.response.status})`);
    } else if (error.request) {
      console.error('请求未收到响应:', error.request);
      ElMessage.error('获取日记失败: 服务器无响应');
    } else {
      console.error('请求配置错误:', error.message);
      ElMessage.error(`获取日记失败: ${error.message}`);
    }

    diaryList.value = [];
  } finally {
    loadingDiaries.value = false;
  }
}

// 标签页切换处理
const handleTabChange = (tab) => {
  if (tab === 'diaries' && diaryList.value.length === 0) {
    fetchDiaries()
  } else if (tab === 'favorites' && favorites.value.length === 0) {
    fetchFavorites()
  } else if (tab === 'comments' && comments.value.length === 0) {
    fetchComments()
  } else if (tab === 'likes' && likes.value.length === 0) {
    fetchLikes()
  }
}

// 查看详情方法
const viewFavoriteDetail = (item) => {
  if (item.location_id) {
    router.push(`/location/${item.location_id}`)
  } else if (item.article_id) {
    router.push(`/diary/detail/${item.article_id}`)
  }
}

const viewCommentDetail = (comment) => {
  if (comment.location_id) {
    router.push(`/location/${comment.location_id}`)
  } else if (comment.article_id) {
    router.push(`/diary/detail/${comment.article_id}`)
  }
}

const viewLikeDetail = (item) => {
  if (item.location_id) {
    router.push(`/location/${item.location_id}`)
  } else if (item.article_id) {
    router.push(`/diary/detail/${item.article_id}`)
  }
}

// 取消收藏
const removeFavorite = async (item) => {
  try {
    const res = await fetch(`http://localhost:5000/api/favorites/remove`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        user_id: userInfo.value.id,
        location_id: item.location_id,
        article_id: item.article_id
      })
    })
    const data = await res.json()
    if (data.code === 0) {
      ElMessage.success('取消收藏成功')
      // 重新获取收藏列表
      fetchFavorites()
    } else {
      ElMessage.error(data.message || '取消收藏失败')
    }
  } catch (e) {
    console.error('取消收藏失败:', e)
    ElMessage.error('取消收藏失败，请稍后再试')
  }
}

// 跳转到推荐页面
const goToRecommend = () => {
  router.push('/recommend')
}

// 监听标签页变化
watch(activeTab, (newVal) => {
  handleTabChange(newVal)
})

// 旅游日记相关
const diaryDialogVisible = ref(false)
const diaryFormRef = ref(null)
const submittingDiary = ref(false)
const newDiary = reactive({
  title: '',
  content: '',
  location: '',
  images: [],
  video: null,
  videoUrl: ''
})

// 视频上传相关
const videoInput = ref(null)

// 表单验证规则
const diaryRules = {
  title: [
    { required: true, message: '请输入游记标题', trigger: 'blur' },
    { min: 2, max: 50, message: '标题长度应在2-50个字符之间', trigger: 'blur' }
  ],
  location: [
    { required: true, message: '请选择或输入旅行地点', trigger: 'change' }
  ],
  content: [
    { required: true, message: '请输入游记内容', trigger: 'blur' },
    { min: 10, message: '内容至少需要10个字符', trigger: 'blur' }
  ]
}

// 地点选项
const locationOptions = ref([
  { value: 1, label: '北京' },
  { value: 2, label: '上海' },
  { value: 3, label: '广州' },
  { value: 4, label: '深圳' },
  { value: 5, label: '杭州' },
  { value: 6, label: '成都' },
  { value: 7, label: '西安' },
  { value: 8, label: '三亚' },
  { value: 9, label: '丽江' },
  { value: 10, label: '大理' }
])

// 打开添加日记对话框
const handleAddDiary = () => {
  diaryDialogVisible.value = true
}

// 图片上传处理
const handleImageUpload = (file) => {
  // 检查文件类型
  const isImage = file.raw.type.startsWith('image/')
  if (!isImage) {
    ElMessage.error('只能上传图片文件!')
    return false
  }

  // 检查文件大小
  const isLt5M = file.raw.size / 1024 / 1024 < 5
  if (!isLt5M) {
    ElMessage.error('图片大小不能超过5MB!')
    return false
  }

  // 读取文件
  const reader = new FileReader()
  reader.onload = (e) => {
    file.url = e.target.result
    // 将图片URL添加到newDiary.images数组中
    if (!newDiary.images.includes(e.target.result)) {
      newDiary.images.push({
        raw: file.raw,
        url: e.target.result
      })
    }
  }
  reader.readAsDataURL(file.raw)
  return false // 阻止自动上传
}

// 移除图片
const handleImageRemove = (file) => {
  // 从newDiary.images数组中移除图片
  const index = newDiary.images.findIndex(img => img.url === file.url)
  if (index !== -1) {
    newDiary.images.splice(index, 1)
  }
}

// 提交日记
const handleDiarySubmit = async () => {
  if (!diaryFormRef.value) return

  diaryFormRef.value.validate(async (valid) => {
    if (!valid) {
      ElMessage.error('请完善表单信息')
      return
    }

    // 开始提交
    submittingDiary.value = true

    try {
      // 获取当前用户ID - 尝试多种方式
      let userId = userInfo.value.id

      // 如果userInfo中没有id，尝试从localStorage获取
      if (!userId) {
        console.log('userInfo中没有id，尝试从localStorage获取')

        // 尝试从currentUser获取
        const currentUser = localStorage.getItem('currentUser')
        if (currentUser) {
          try {
            const parsed = JSON.parse(currentUser)
            userId = parsed.id
            console.log('从localStorage.currentUser获取到userId:', userId)
          } catch (e) {
            console.error('解析localStorage.currentUser失败:', e)
          }
        }

        // 如果还是没有，尝试直接从localStorage.userId获取
        if (!userId) {
          userId = localStorage.getItem('userId')
          console.log('从localStorage.userId获取到userId:', userId)
        }

        // 如果获取到了userId，更新userInfo
        if (userId) {
          userInfo.value.id = userId
          console.log('已更新userInfo.id:', userInfo.value.id)
        }
      }

      // 打印调试信息
      console.log('提交日记使用的用户ID:', userId)
      console.log('localStorage中的信息:', {
        currentUser: localStorage.getItem('currentUser'),
        userId: localStorage.getItem('userId'),
        authToken: localStorage.getItem('authToken'),
        token: localStorage.getItem('token'),
        userType: localStorage.getItem('userType')
      })

      if (!userId) {
        ElMessage.error('用户未登录，请先登录')
        submittingDiary.value = false
        return
      }

      // 上传图片（如果有）
      let imageUrl = null
      if (newDiary.images.length > 0) {
        try {
          const formData = new FormData()
          formData.append('file', newDiary.images[0].raw)

          const response = await axios.post('http://localhost:5000/api/upload/image', formData)

          if (response.data.code === 0) {
            imageUrl = response.data.data.url
          }
        } catch (error) {
          console.error('图片上传失败:', error)
          ElMessage.warning('图片上传失败，将只保存文字内容')
        }
      }

      // 上传视频（如果有）
      let videoUrl = null
      if (newDiary.video) {
        try {
          const videoFormData = new FormData()
          videoFormData.append('file', newDiary.video)

          const videoResponse = await axios.post('http://localhost:5000/api/upload/video', videoFormData)

          if (videoResponse.data.code === 0) {
            videoUrl = videoResponse.data.data.url
          }
        } catch (error) {
          console.error('视频上传失败:', error)
          ElMessage.warning('视频上传失败，将只保存其他内容')
        }
      }

      // 准备文章数据
      const articleData = {
        user_id: userId,
        title: newDiary.title,
        content: newDiary.content,
        location_id: newDiary.location
      }

      // 如果成功上传了图片，添加到文章数据中
      if (imageUrl) {
        articleData.image_url = imageUrl
      }

      // 如果成功上传了视频，添加到文章数据中
      if (videoUrl) {
        articleData.video_url = videoUrl
      }

      // 提交文章数据
      const response = await axios.post('http://localhost:5000/api/articles', articleData)

      if (response.data.code === 0) {
        // 添加到日记列表
        const newArticle = {
          id: response.data.data.article_id,
          title: newDiary.title,
          content: newDiary.content,
          createTime: Date.now(),
          images: imageUrl ? [getFullImageUrl(imageUrl)] : [],
          video: videoUrl ? getFullImageUrl(videoUrl) : null,
          commentsCount: 0,
          likes: 0
        }

        // 打印调试信息
        console.log('新添加的日记:', {
          原始图片URL: imageUrl,
          处理后图片URL: newArticle.images,
          原始视频URL: videoUrl,
          处理后视频URL: newArticle.video
        })

        // 添加到列表开头
        diaryList.value.unshift(newArticle)

        // 关闭对话框
        diaryDialogVisible.value = false

        // 重置表单
        resetDiaryForm()

        // 显示成功消息
        ElMessage.success('旅游日记发布成功')

        // 切换到日记标签页
        activeTab.value = 'diaries'
      } else {
        ElMessage.error(response.data.message || '旅游日记发布失败')
      }
    } catch (error) {
      console.error('旅游日记发布失败:', error)
      ElMessage.error('旅游日记发布失败，请稍后重试')
    } finally {
      submittingDiary.value = false
    }
  })
}

// 触发视频上传
const triggerVideoUpload = () => {
  if (videoInput.value) {
    videoInput.value.click()
  }
}

// 处理视频上传
const handleVideoUpload = (event) => {
  const file = event.target.files[0]
  if (!file) return

  // 检查文件类型
  const isVideo = file.type.startsWith('video/')
  if (!isVideo) {
    ElMessage.error('请上传视频文件!')
    return
  }

  // 检查文件大小 (50MB)
  const isLt50M = file.size / 1024 / 1024 < 50
  if (!isLt50M) {
    ElMessage.error('视频大小不能超过50MB!')
    return
  }

  // 读取文件并预览
  const reader = new FileReader()
  reader.onload = (e) => {
    newDiary.video = file
    newDiary.videoUrl = e.target.result
  }
  reader.readAsDataURL(file)
}

// 移除视频
const removeVideo = () => {
  newDiary.video = null
  newDiary.videoUrl = ''
  if (videoInput.value) {
    videoInput.value.value = ''
  }
}

// 测试API函数
const testFetchDiaries = async () => {
  try {
    ElMessage.info('正在测试API，请查看控制台输出');

    // 确保有用户ID
    if (!userInfo.value.id) {
      ElMessage.error('用户ID不存在，无法测试');
      return;
    }

    // 直接使用axios进行测试，便于查看详细信息
    const apiUrl = `http://localhost:5000/api/articles/user/${userInfo.value.id}`;
    console.log('测试API:', apiUrl);
    console.log('用户ID:', userInfo.value.id);
    console.log('Token:', localStorage.getItem('token') || localStorage.getItem('authToken'));

    // 发送请求
    const response = await axios.get(apiUrl, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token') || localStorage.getItem('authToken')}`
      }
    });

    console.log('API测试响应状态:', response.status);
    console.log('API测试响应头:', response.headers);
    console.log('API测试响应数据:', response.data);

    // 显示结果
    if (response.data.code === 0) {
      const articles = Array.isArray(response.data.data) ? response.data.data : [];

      if (articles.length > 0) {
        ElMessage.success(`API测试成功，找到${articles.length}篇日记`);
        // 显示找到的文章标题
        console.log('找到的文章:', articles.map(a => a.title));
        // 重新加载数据
        await fetchDiaries();
      } else {
        ElMessage.warning('API测试成功，但未找到日记数据');
        console.log('响应中没有文章数据');
      }
    } else {
      ElMessage.error(`API测试失败: ${response.data.message || '未知错误'}`);
      console.error('API错误响应:', response.data);
    }
  } catch (error) {
    console.error('API测试异常:', error);

    // 详细记录错误信息
    if (error.response) {
      console.error('错误响应数据:', error.response.data);
      console.error('错误状态码:', error.response.status);
      console.error('错误响应头:', error.response.headers);

      ElMessage.error(`API测试失败: ${error.response.data?.message || '服务器错误'} (${error.response.status})`);
    } else if (error.request) {
      console.error('请求未收到响应:', error.request);
      ElMessage.error('API测试失败: 服务器无响应');
    } else {
      console.error('请求配置错误:', error.message);
      ElMessage.error(`API测试失败: ${error.message}`);
    }

    // 尝试使用fetch API作为备选方案
    try {
      console.log('尝试使用fetch API作为备选方案...');
      const fetchResponse = await fetch(apiUrl);
      const fetchData = await fetchResponse.json();
      console.log('Fetch API响应:', fetchData);

      if (fetchResponse.ok) {
        ElMessage.info('Fetch API请求成功，请查看控制台');
      } else {
        ElMessage.warning(`Fetch API请求失败: ${fetchData.message || '未知错误'}`);
      }
    } catch (fetchError) {
      console.error('Fetch API请求也失败:', fetchError);
    }
  }
};

// 处理图片加载错误
const handleImageError = (e) => {
  console.error('图片加载失败:', e.target.src)
  // 可以设置一个默认图片
  e.target.src = require('@/assets/belog.jpg')
  // 或者隐藏图片
  // e.target.style.display = 'none'
}

// 处理视频加载错误
const handleVideoError = (e) => {
  console.error('视频加载失败:', e.target.src)
  // 隐藏视频元素
  e.target.style.display = 'none'
  // 显示错误信息
  const errorDiv = document.createElement('div')
  errorDiv.className = 'video-error'
  errorDiv.textContent = '视频加载失败'
  e.target.parentNode.appendChild(errorDiv)
}

// 重置日记表单
const resetDiaryForm = () => {
  if (diaryFormRef.value) {
    diaryFormRef.value.resetFields()
  }
  newDiary.title = ''
  newDiary.content = ''
  newDiary.location = ''
  newDiary.images = []
  newDiary.video = null
  newDiary.videoUrl = ''
}

// 获取地点列表
const fetchLocations = async () => {
  try {
    const response = await axios.get('http://localhost:5000/api/locations')
    if (response.data.code === 0 && response.data.data) {
      locationOptions.value = response.data.data.map(location => ({
        value: location.location_id,
        label: location.name
      }))
    }
  } catch (error) {
    console.error('获取地点列表失败:', error)
  }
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
.global-diary-actions {
  position: fixed;
  right: 30px;
  bottom: 150px;
  z-index: 100;
}

.global-diary-actions .add-diary-btn {
  font-size: 16px;
  padding: 12px 20px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  transition: all 0.3s ease;
}

.global-diary-actions .add-diary-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
}

.memory-corner {
  position: fixed;
  right: 30px;
  bottom: 90px;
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
  z-index: 100;
  cursor: pointer;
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
.user-tabs {
  margin-top: 20px;
}

.tab-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  padding: 0 5px;
}

.tab-label .el-icon {
  font-size: 18px;
}

:deep(.el-tabs__item) {
  font-size: 16px;
  padding: 0 20px;
  height: 50px;
  line-height: 50px;
}

:deep(.el-tabs__item.is-active) {
  font-weight: bold;
  color: #409EFF;
}

:deep(.el-tabs__active-bar) {
  height: 3px;
  background-color: #409EFF;
}

.favorite-card, .comment-card, .like-card {
  margin-bottom: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
}

.favorite-card:hover, .comment-card:hover, .like-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

.favorite-header, .comment-header, .like-header {
  border-bottom: 1px solid #f0f0f0;
  padding-bottom: 10px;
  margin-bottom: 10px;
}

.favorite-title, .like-title {
  margin: 0 0 8px 0;
  font-size: 18px;
  color: #303133;
}

.favorite-date, .like-date {
  font-size: 12px;
  color: #909399;
}

.favorite-content, .comment-content, .like-content {
  margin-bottom: 15px;
}

.favorite-excerpt, .like-excerpt {
  color: #606266;
  line-height: 1.6;
}

.favorite-footer, .comment-footer, .like-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

:deep(.el-timeline-item__node) {
  background-color: #409EFF;
}

:deep(.el-timeline-item__tail) {
  border-left-color: #e4e7ed;
}

:deep(.el-timeline-item__timestamp) {
  color: #909399;
}

:deep(.el-timeline-item__content) {
  padding-bottom: 20px;
}

/* 日记相关样式 */
/* 移除了.diary-actions样式，避免在其他标签页中显示 */

.add-diary-btn {
  padding: 10px 20px;
  font-size: 16px;
}

.diary-uploader {
  width: 100%;
}

.upload-item {
  position: relative;
  width: 100%;
  height: 100%;
}

.upload-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.upload-actions {
  position: absolute;
  top: 0;
  right: 0;
  padding: 5px;
  background-color: rgba(0, 0, 0, 0.5);
  border-radius: 0 0 0 4px;
}

.delete-icon {
  color: #fff;
  cursor: pointer;
  font-size: 16px;
}

.delete-icon:hover {
  color: #f56c6c;
}

.upload-tip {
  margin-top: 10px;
  color: #909399;
  font-size: 12px;
  display: flex;
  align-items: center;
  gap: 5px;
}

/* 视频上传相关样式 */
.video-upload-container {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.video-upload-button {
  width: 100%;
  height: 120px;
  border: 1px dashed #d9d9d9;
  border-radius: 6px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  transition: border-color 0.3s;
}

.video-upload-button:hover {
  border-color: #409EFF;
}

.video-upload-button .el-icon {
  font-size: 28px;
  color: #8c939d;
  margin-bottom: 8px;
}

.video-upload-button span {
  color: #8c939d;
}

.video-preview {
  width: 100%;
  border-radius: 6px;
  overflow: hidden;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.preview-video {
  width: 100%;
  max-height: 300px;
  object-fit: contain;
  background-color: #000;
}

.video-actions {
  padding: 10px;
  display: flex;
  justify-content: flex-end;
  background-color: #f5f7fa;
}

/* 加载状态容器 */
.loading-container {
  padding: 20px;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

/* 日记视频样式 */
.diary-video {
  width: 100%;
  max-height: 300px;
  border-radius: 4px;
  margin-top: 10px;
  background-color: #000;
}

/* 视频错误提示 */
.video-error {
  padding: 10px;
  color: #f56c6c;
  text-align: center;
  background-color: #fef0f0;
  border-radius: 4px;
  margin-top: 5px;
}

/* 调试按钮样式 */
.debug-actions {
  display: flex;
  gap: 10px;
  justify-content: center;
  margin-top: 15px;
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