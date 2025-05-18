<template>
  <div class="diary-detail">
    <div class="container">
      <div class="back-button" @click="goBack">
        <el-icon><ArrowLeft /></el-icon> 返回
      </div>

      <div v-if="loading" class="loading">
        <el-skeleton :rows="10" animated />
      </div>

      <div v-else-if="error" class="error">
        <el-alert
          title="加载失败"
          type="error"
          description="无法加载日记详情，请稍后再试。"
          show-icon
        />
      </div>

      <div v-else class="diary-content">
        <div class="diary-header">
          <h1>{{ diary.title }}</h1>
          <div class="diary-meta">
            <span class="author">
              <el-icon><User /></el-icon> {{ diary.username }}
            </span>
            <span class="date">
              <el-icon><Calendar /></el-icon> {{ formatDate(diary.created_at) }}
            </span>
            <span class="views">
              <el-icon><View /></el-icon> {{ diary.popularity || 0 }} 阅读
            </span>
          </div>
        </div>

        <div class="diary-body">
          <div class="location-info" v-if="diary.location_name">
            <h3>
              <el-icon><Location /></el-icon>
              {{ diary.location_name }}
            </h3>
            <p class="location-desc">{{ diary.location && diary.location.description || '暂无地点描述' }}</p>
          </div>

          <div class="content" v-html="diary.content"></div>

          <!-- 图片展示区域 -->
          <div class="media-section" v-if="diary.image_url">
            <h3>图片展示</h3>
            <div class="images">
              <el-image
                :src="getFullImageUrl(diary.image_url)"
                :preview-src-list="[getFullImageUrl(diary.image_url)]"
              >
                <template #error>
                  <div class="image-error">
                    <el-icon><PictureFilled /></el-icon>
                  </div>
                </template>
              </el-image>
            </div>
          </div>

          <!-- 视频展示区域 -->
          <div class="media-section" v-if="diary.video_url">
            <h3>视频展示</h3>
            <div class="video-container">
              <video controls class="diary-video" :src="getFullImageUrl(diary.video_url)">
                您的浏览器不支持视频播放
              </video>
            </div>
          </div>
        </div>

        <div class="diary-footer">
          <!-- 评分显示 -->
          <div class="rating-display">
            <h3>评分</h3>
            <div class="rating-info">
              <el-rate
                v-model="diary.avgRating"
                disabled
                show-score
                text-color="#ff9900"
                score-template="{value} 分"
              ></el-rate>
              <span class="rating-count">{{ diary.ratingCount || 0 }} 人评分</span>
            </div>
          </div>

          <div class="actions">
            <el-button type="text" @click="handleLike">
              <el-icon :class="{ 'liked-icon': isLiked }"><ThumbUp /></el-icon>
              {{ likeCount || 0 }} 点赞
            </el-button>
            <el-button type="text" @click="focusComment">
              <el-icon><ChatDotRound /></el-icon>
              {{ diary.comments && diary.comments.length || 0 }} 评论
            </el-button>
            <el-button type="text" @click="handleFavorite">
              <el-icon :class="{ 'favorited-icon': isFavorited }"><Collection /></el-icon>
              {{ isFavorited ? '已收藏' : '收藏' }}
            </el-button>
            <el-button type="text" @click="ratingDialogVisible = true">
              <el-icon><StarFilled /></el-icon>
              评分
            </el-button>
          </div>

          <div class="comments-section">
            <h3>评论 ({{ diary.comments && diary.comments.length || 0 }})</h3>

            <div class="comment-form">
              <el-input
                v-model="newComment"
                type="textarea"
                :rows="3"
                placeholder="写下你的评论..."
                ref="commentInput"
              ></el-input>
              <el-button type="primary" @click="submitComment" :disabled="!newComment.trim()">
                发表评论
              </el-button>
            </div>

            <div class="comments-list" v-if="diary.comments && diary.comments.length > 0">
              <div class="comment-item" v-for="(comment, index) in diary.comments" :key="index">
                <div class="comment-avatar">
                  <el-avatar :src="comment.avatar || 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'"></el-avatar>
                </div>
                <div class="comment-content">
                  <div class="comment-header">
                    <span class="comment-author">{{ comment.username }}</span>
                    <span class="comment-date">{{ formatDate(comment.createTime) }}</span>
                  </div>
                  <div class="comment-text">{{ comment.content }}</div>
                </div>
              </div>
            </div>

            <div class="no-comments" v-else>
              <el-empty description="此处空空如也" :image-size="100">
                <template #description>
                  <p>此处空空如也，快来发表第一条评论吧！</p>
                </template>
              </el-empty>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- 评分对话框 -->
  <el-dialog
    v-model="ratingDialogVisible"
    title="为日志评分"
    width="400px"
    center
  >
    <div class="rating-dialog-content">
      <p class="rating-dialog-tip">请为这篇日志评分（1-5分）</p>
      <el-rate
        v-model="userRating"
        :colors="['#FFCDD2', '#FF5722', '#E53935']"
        :show-text="true"
        :texts="['1分', '2分', '3分', '4分', '5分']"
        class="rating-stars"
      ></el-rate>
    </div>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="ratingDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitRating" :disabled="!userRating">提交评分</el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { ArrowLeft, User, Calendar, View, Location, ChatDotRound, Collection, StarFilled, PictureFilled, ThumbUp } from '@element-plus/icons-vue';
import axios from 'axios';
import { getCurrentUser } from '@/api/auth';
import { like } from '@/api/articles';

const route = useRoute();
const router = useRouter();

// 状态
const loading = ref(true);
const error = ref(false);
const newComment = ref('');
const commentInput = ref(null);
const currentUser = ref(null);
const isFavorited = ref(false);
const isLiked = ref(false);
const likeCount = ref(0);
const ratingDialogVisible = ref(false);
const userRating = ref(0);

// 日记数据
const diary = ref({
  article_id: 0,
  user_id: 0,
  username: '用户名',
  title: '旅行日记标题',
  content: '<p>这是日记内容，支持HTML格式。</p><p>可以包含多个段落和格式化文本。</p>',
  location_id: 0,
  location_name: '旅行地点',
  location: {
    name: '旅行地点',
    description: '地点描述'
  },
  popularity: 123, // 浏览量
  evaluation: 0, // 评分
  likes: 45,
  liked: false,
  image_url: null, // 图片URL
  video_url: null, // 视频URL
  created_at: new Date().toISOString(),
  updated_at: new Date().toISOString(),
  comments: [],
  avgRating: 0, // 平均评分
  ratingCount: 0 // 评分人数
});

// 格式化日期
const formatDate = (date) => {
  if (!date) return '';
  const d = new Date(date);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
};

// 处理图片和视频URL
const backendBaseUrl = 'http://localhost:5000';
const getFullImageUrl = (url) => {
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
};

// 返回上一页
const goBack = () => {
  router.back();
};

// 获取日记详情
const fetchDiaryDetail = async () => {
  loading.value = true;
  error.value = false;

  try {
    const diaryId = route.params.id;
    console.log('获取日记详情，ID:', diaryId);

    const response = await axios.get(`http://localhost:5000/api/articles/${diaryId}`);
    console.log('日记详情响应:', response);

    if (response.data && response.data.code === 0 && response.data.data) {
      diary.value = response.data.data;
      console.log('日记详情:', diary.value);

      // 检查是否已收藏
      checkIfFavorited();

      // 获取文章评论
      fetchArticleComments();

      // 获取用户评分
      fetchUserRating();

      // 检查是否已点赞
      checkIfLiked();

      // 获取点赞数
      fetchLikeCount();
    } else {
      error.value = true;
      ElMessage.error('获取日记详情失败');
    }
  } catch (err) {
    console.error('获取日记详情失败:', err);
    error.value = true;
    ElMessage.error('获取日记详情失败，请稍后再试');
  } finally {
    loading.value = false;
  }
};

// 获取文章评论
const fetchArticleComments = async () => {
  try {
    if (!diary.value || !diary.value.article_id) return;

    console.log('获取文章评论，文章ID:', diary.value.article_id);
    const response = await axios.get(`http://localhost:5000/api/article_comment/${diary.value.article_id}`);
    console.log('文章评论响应:', response);

    if (response.data && response.data.code === 0) {
      // 处理评论数据
      const comments = response.data.data || [];
      diary.value.comments = comments.map(comment => ({
        id: comment.comment_id,
        username: comment.username || '未知用户',
        avatar: comment.avatar || 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png',
        content: comment.content,
        createTime: comment.created_at
      }));
    } else {
      console.warn('获取文章评论失败:', response.data?.message);
      diary.value.comments = [];
    }
  } catch (error) {
    console.error('获取文章评论失败:', error);
    diary.value.comments = [];
  }
};

// 获取用户评分
const fetchUserRating = async () => {
  try {
    if (!currentUser.value || !diary.value || !diary.value.article_id) return;

    // 确保用户ID存在
    const userId = currentUser.value.user_id || currentUser.value.id;
    if (!userId) return;

    console.log('获取用户评分，用户ID:', userId, '文章ID:', diary.value.article_id);
    const response = await axios.post(`http://localhost:5000/api/article_score/get_user_score`, {
      user_id: userId,
      article_id: diary.value.article_id
    });
    console.log('用户评分响应:', response);

    if (response.data && response.data.code === 0 && response.data.data) {
      userRating.value = response.data.data.score;
    }
  } catch (error) {
    console.error('获取用户评分失败:', error);
  }
};

// 检查是否已点赞
const checkIfLiked = async () => {
  try {
    if (!currentUser.value || !diary.value || !diary.value.article_id) return;

    // 确保用户ID存在 - 尝试多种可能的属性名
    let userId = currentUser.value.user_id ||
                currentUser.value.id ||
                localStorage.getItem('userId');

    // 确保userId是数字类型
    userId = parseInt(userId, 10);

    if (!userId || isNaN(userId)) {
      console.error('无法获取有效的用户ID，当前用户信息:', currentUser.value);
      return;
    }

    // 确保文章ID是数字类型
    const articleId = parseInt(diary.value.article_id, 10);

    if (!articleId || isNaN(articleId)) {
      console.error('无效的文章ID:', diary.value.article_id);
      return;
    }

    console.log('检查是否已点赞，用户ID:', userId, '文章ID:', articleId);
    const response = await like.checkLike(userId, articleId);
    console.log('点赞状态响应:', response);

    if (response.data && response.data.code === 0) {
      isLiked.value = response.data.data.is_liked;
      console.log('点赞状态:', isLiked.value ? '已点赞' : '未点赞');
    }

    // 获取点赞数
    await fetchLikeCount();
  } catch (error) {
    console.error('检查点赞状态失败:', error);
  }
};

// 获取点赞数
const fetchLikeCount = async () => {
  try {
    if (!diary.value || !diary.value.article_id) return;

    // 确保文章ID是数字类型
    const articleId = parseInt(diary.value.article_id, 10);

    if (!articleId || isNaN(articleId)) {
      console.error('无效的文章ID:', diary.value.article_id);
      return;
    }

    console.log('获取点赞数，文章ID:', articleId);
    const response = await like.getLikeCount(articleId);
    console.log('点赞数响应:', response);

    if (response.data && response.data.code === 0) {
      likeCount.value = response.data.data.like_count;
      console.log('文章点赞数:', likeCount.value);
    }
  } catch (error) {
    console.error('获取点赞数失败:', error);
  }
};

// 点赞/取消点赞
const handleLike = async () => {
  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      // 尝试从localStorage获取用户信息
      const userStr = localStorage.getItem('currentUser');
      if (userStr) {
        try {
          currentUser.value = JSON.parse(userStr);
        } catch (e) {
          console.error('解析用户信息失败:', e);
        }
      }

      // 如果仍然没有用户信息，提示登录
      if (!currentUser.value) {
        ElMessage.warning('请先登录后再点赞');
        router.push('/login');
        return;
      }
    }

    // 确保用户ID存在 - 尝试多种可能的属性名
    let userId = currentUser.value.user_id ||
                currentUser.value.id ||
                localStorage.getItem('userId');

    // 确保userId是数字类型
    userId = parseInt(userId, 10);

    if (!userId || isNaN(userId)) {
      console.error('无法获取有效的用户ID，当前用户信息:', currentUser.value);
      ElMessage.warning('用户信息不完整，请重新登录');
      return;
    }

    // 确保文章ID是数字类型
    const articleId = parseInt(diary.value.article_id, 10);

    if (!articleId || isNaN(articleId)) {
      console.error('无效的文章ID:', diary.value.article_id);
      ElMessage.error('无法获取文章信息');
      return;
    }

    console.log('点赞操作 - 用户ID:', userId, '文章ID:', articleId);

    // 更新UI
    const oldLikeStatus = isLiked.value;
    isLiked.value = !oldLikeStatus;
    likeCount.value = likeCount.value + (isLiked.value ? 1 : -1);

    // 调用API
    const response = isLiked.value
      ? await like.likeArticle(userId, articleId)
      : await like.unlikeArticle(userId, articleId);

    console.log('点赞操作响应:', response);

    if (response.data && response.data.code === 0) {
      // 更新点赞数
      likeCount.value = response.data.data.like_count;
      ElMessage.success(isLiked.value ? '点赞成功' : '已取消点赞');
    } else {
      // 如果API调用失败，回滚UI更改
      isLiked.value = oldLikeStatus;
      likeCount.value = likeCount.value + (isLiked.value ? 1 : -1);
      ElMessage.error(response.data?.message || '点赞操作失败');
    }
  } catch (error) {
    console.error('点赞操作失败:', error);
    // 回滚UI更改
    isLiked.value = !isLiked.value;
    likeCount.value = likeCount.value + (isLiked.value ? 1 : -1);
    ElMessage.error('点赞操作失败，请稍后再试');
  }
};

// 聚焦评论输入框
const focusComment = () => {
  if (commentInput.value) {
    commentInput.value.focus();
  }
};

// 提交评论
const submitComment = async () => {
  if (!newComment.value.trim()) return;

  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      const userResponse = await getCurrentUser();
      if (userResponse && userResponse.status === 'success' && userResponse.user) {
        currentUser.value = userResponse.user;
      } else {
        ElMessage.warning('请先登录后再评论');
        router.push('/login');
        return;
      }
    }

    // 确保用户ID存在
    const userId = currentUser.value.user_id || currentUser.value.id;
    if (!userId) {
      ElMessage.warning('用户信息不完整，请重新登录');
      return;
    }

    console.log('提交评论:', {
      article_id: diary.value.article_id,
      user_id: userId,
      content: newComment.value
    });

    // 调用API
    const response = await axios.post('http://localhost:5000/api/article_comment', {
      article_id: diary.value.article_id,
      user_id: userId,
      content: newComment.value
    });

    console.log('评论提交响应:', response);

    if (response.data && response.data.code === 0) {
      // 确保comments是数组
      if (!Array.isArray(diary.value.comments)) {
        diary.value.comments = [];
      }

      // 添加新评论到列表
      diary.value.comments.unshift({
        id: response.data.data.comment_id,
        username: currentUser.value.username,
        avatar: currentUser.value.avatar || 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png',
        content: newComment.value,
        createTime: new Date()
      });

      // 清空评论框
      newComment.value = '';

      ElMessage.success('评论发表成功');
    } else {
      ElMessage.error(response.data?.message || '评论发表失败');
    }
  } catch (error) {
    console.error('评论发表失败:', error);
    ElMessage.error('评论发表失败，请稍后再试');
  }
};

// 检查是否已收藏
const checkIfFavorited = async () => {
  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      // 尝试从localStorage获取用户信息
      const userStr = localStorage.getItem('currentUser');
      if (userStr) {
        try {
          currentUser.value = JSON.parse(userStr);
        } catch (e) {
          console.error('解析用户信息失败:', e);
        }
      }

      // 如果仍然没有用户信息，直接返回
      if (!currentUser.value) {
        return;
      }
    }

    // 确保用户ID存在 - 尝试多种可能的属性名
    const userId = currentUser.value.user_id ||
                  currentUser.value.id ||
                  localStorage.getItem('userId');

    if (!userId) {
      console.error('无法获取用户ID，当前用户信息:', currentUser.value);
      return;
    }

    console.log('检查收藏状态 - 用户ID:', userId, '文章ID:', diary.value.article_id);

    // 调用API检查是否已收藏
    const response = await axios.post(`http://localhost:5000/api/favorites/check`, {
      user_id: userId,
      article_id: diary.value.article_id
    });

    console.log('收藏状态响应:', response);

    if (response.data && response.data.code === 0) {
      isFavorited.value = response.data.data.is_favorite;
      console.log('收藏状态:', isFavorited.value ? '已收藏' : '未收藏');
    }
  } catch (error) {
    console.error('检查收藏状态失败:', error);
  }
};

// 收藏/取消收藏
const handleFavorite = async () => {
  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      // 尝试从localStorage获取用户信息
      const userStr = localStorage.getItem('currentUser');
      if (userStr) {
        try {
          currentUser.value = JSON.parse(userStr);
        } catch (e) {
          console.error('解析用户信息失败:', e);
        }
      }

      // 如果仍然没有用户信息，提示登录
      if (!currentUser.value) {
        ElMessage.warning('请先登录后再收藏');
        router.push('/login');
        return;
      }
    }

    // 确保用户ID存在 - 尝试多种可能的属性名
    const userId = currentUser.value.user_id ||
                  currentUser.value.id ||
                  localStorage.getItem('userId');

    if (!userId) {
      console.error('无法获取用户ID，当前用户信息:', currentUser.value);
      ElMessage.warning('用户信息不完整，请重新登录');
      return;
    }

    console.log('收藏操作 - 用户ID:', userId, '文章ID:', diary.value.article_id);

    // 更新UI
    isFavorited.value = !isFavorited.value;

    // 调用API
    const endpoint = isFavorited.value ? 'add' : 'remove';
    const response = await axios.post(`http://localhost:5000/api/favorites/${endpoint}`, {
      user_id: userId,
      article_id: diary.value.article_id
    });

    console.log('收藏操作响应:', response);

    if (response.data && response.data.code === 0) {
      ElMessage.success(isFavorited.value ? '收藏成功' : '已取消收藏');
    } else {
      // 如果API调用失败，回滚UI更改
      isFavorited.value = !isFavorited.value;
      ElMessage.error(response.data?.message || (isFavorited.value ? '收藏失败' : '取消收藏失败'));
    }
  } catch (error) {
    console.error('收藏操作失败:', error);
    // 回滚UI更改
    isFavorited.value = !isFavorited.value;
    ElMessage.error('收藏操作失败，请稍后再试');
  }
};

// 提交评分
const submitRating = async () => {
  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      const userResponse = await getCurrentUser();
      if (userResponse && userResponse.status === 'success' && userResponse.user) {
        currentUser.value = userResponse.user;
      } else {
        ElMessage.warning('请先登录后再评分');
        router.push('/login');
        return;
      }
    }

    // 确保用户ID存在
    const userId = currentUser.value.user_id || currentUser.value.id;
    if (!userId) {
      ElMessage.warning('用户信息不完整，请重新登录');
      return;
    }

    if (!userRating.value) {
      ElMessage.warning('请选择评分');
      return;
    }

    console.log('提交评分:', {
      article_id: diary.value.article_id,
      user_id: userId,
      score: userRating.value
    });

    // 调用API
    const response = await axios.post('http://localhost:5000/api/article_score', {
      article_id: diary.value.article_id,
      user_id: userId,
      score: userRating.value
    });

    console.log('评分提交响应:', response);

    if (response.data) {
      // 获取最新的平均评分
      try {
        const avgResponse = await axios.get(`http://localhost:5000/api/article_score/get_average_score/${diary.value.article_id}`);
        console.log('获取平均评分响应:', avgResponse);

        if (avgResponse.data && avgResponse.data.average_score) {
          diary.value.avgRating = avgResponse.data.average_score;
        }
      } catch (err) {
        console.error('获取平均评分失败:', err);
      }

      // 更新评分计数
      diary.value.ratingCount = (diary.value.ratingCount || 0) + 1;

      ElMessage.success('评分提交成功，感谢您的反馈！');
      ratingDialogVisible.value = false;
    } else {
      ElMessage.error('评分提交失败');
    }
  } catch (error) {
    console.error('评分提交失败:', error);
    ElMessage.error('评分提交失败，请稍后再试');
  }
};

// 获取当前用户信息
const fetchCurrentUser = async () => {
  try {
    const response = await getCurrentUser();
    if (response && response.status === 'success' && response.user) {
      currentUser.value = response.user;
    }
  } catch (error) {
    console.error('获取用户信息失败:', error);
  }
};

// 组件挂载时获取数据
onMounted(() => {
  fetchDiaryDetail();
  fetchCurrentUser();
});
</script>

<style scoped>
.diary-detail {
  padding: 20px 0;
}

.container {
  max-width: 800px;
  margin: 0 auto;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 20px;
}

.back-button {
  margin-bottom: 20px;
  cursor: pointer;
  display: inline-block;
  color: #409EFF;
}

.diary-header {
  margin-bottom: 20px;
  border-bottom: 1px solid #eee;
  padding-bottom: 15px;
}

.diary-header h1 {
  margin-top: 0;
  margin-bottom: 10px;
  font-size: 24px;
}

.diary-meta {
  color: #909399;
  font-size: 14px;
}

.diary-meta span {
  margin-right: 15px;
}

.location-info {
  background: #f5f7fa;
  padding: 15px;
  border-radius: 4px;
  margin-bottom: 20px;
}

.location-info h3 {
  margin-top: 0;
  margin-bottom: 10px;
  color: #303133;
}

.location-desc {
  color: #606266;
  margin: 0;
}

.content {
  line-height: 1.6;
  margin-bottom: 20px;
}

.images {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 20px;
}

.images .el-image {
  width: 200px;
  height: 150px;
  border-radius: 4px;
  overflow: hidden;
}

.image-error {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
  background: #f5f7fa;
  color: #909399;
}

.diary-footer {
  margin-top: 30px;
}

.actions {
  display: flex;
  justify-content: space-around;
  margin-bottom: 20px;
  padding-bottom: 20px;
  border-bottom: 1px solid #eee;
}

.comments-section h3 {
  margin-bottom: 15px;
}

.comment-form {
  margin-bottom: 20px;
}

.comment-form .el-button {
  margin-top: 10px;
  float: right;
}

.comments-list {
  margin-top: 20px;
}

.comment-item {
  display: flex;
  margin-bottom: 15px;
  padding-bottom: 15px;
  border-bottom: 1px solid #eee;
}

.comment-avatar {
  margin-right: 15px;
}

.comment-content {
  flex: 1;
}

.comment-header {
  margin-bottom: 5px;
}

.comment-author {
  font-weight: bold;
  margin-right: 10px;
}

.comment-date {
  color: #909399;
  font-size: 12px;
}

.no-comments {
  text-align: center;
  color: #909399;
  padding: 20px 0;
}

/* 点赞和收藏图标样式 */
.liked-icon {
  color: #E53935;
}

.favorited-icon {
  color: #FF9800;
}

/* 评分对话框样式 */
.rating-dialog-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px 0;
}

.rating-dialog-tip {
  margin-bottom: 20px;
  color: #606266;
}

.rating-stars {
  margin-bottom: 20px;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

/* 媒体区域样式 */
.media-section {
  margin-bottom: 30px;
}

.media-section h3 {
  margin-bottom: 15px;
  font-size: 18px;
  color: #303133;
  border-left: 3px solid #409EFF;
  padding-left: 10px;
}

/* 视频容器样式 */
.video-container {
  width: 100%;
  margin-bottom: 20px;
}

.diary-video {
  width: 100%;
  max-height: 450px;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

/* 评分显示样式 */
.rating-display {
  margin-bottom: 20px;
  padding: 15px;
  background: #f5f7fa;
  border-radius: 8px;
}

.rating-display h3 {
  margin-top: 0;
  margin-bottom: 10px;
  font-size: 16px;
  color: #303133;
}

.rating-info {
  display: flex;
  align-items: center;
}

.rating-count {
  margin-left: 10px;
  color: #909399;
  font-size: 14px;
}
</style>
