<template>
  <div class="diary-community">
    <!-- 页面头部 -->
    <div class="community-header">
      <h1 class="community-title">旅行游记社区</h1>
      <div class="community-actions">
        <el-button type="primary" @click="handlePostClick" class="publish-btn">
          <el-icon><Plus /></el-icon> 发布游记
        </el-button>
      </div>
    </div>

    <!-- 搜索和筛选区域 -->
    <div class="search-filter-container">
      <div class="search-box">
        <el-input
          v-model="searchQuery"
          placeholder="搜索游记标题或内容..."
          clearable
          @input="handleSearch"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>
      </div>

      <div class="filter-options">
        <span class="filter-label">排序方式：</span>
        <el-radio-group v-model="sortOption" @change="handleSort">
          <el-radio-button label="latest">最新发布</el-radio-button>
          <el-radio-button label="heat">热度最高</el-radio-button>
          <el-radio-button label="rating">评分最高</el-radio-button>
        </el-radio-group>
      </div>
    </div>

    <!-- 游记列表 -->
    <div class="diary-list" v-if="displayedDiaryList.length">
      <el-row :gutter="20">
        <el-col :span="24" v-for="diary in displayedDiaryList" :key="diary.id">
          <el-card class="diary-card">
            <div class="diary-header">
              <div class="author-info">
                <img :src="diary.author.avatar" class="author-avatar">
                <div>
                  <h3 class="author-name">{{ diary.author.username }}</h3>
                  <span class="post-date">{{ formatDate(diary.createTime) }}</span>
                </div>
              </div>
            </div>

            <div class="diary-content">
              <h2 class="diary-title">{{ diary.title }}</h2>

              <!-- 标签区域 -->
              <div class="diary-tags">
                <el-tag
                  v-for="(tag, index) in getDefaultTags(diary.title)"
                  :key="index"
                  size="small"
                  type="info"
                  effect="plain"
                  class="diary-tag"
                >
                  {{ tag }}
                </el-tag>
              </div>

              <p class="diary-excerpt" v-if="diary.content">{{ stripHtml(diary.content).substring(0, 150) }}{{ stripHtml(diary.content).length > 150 ? '...' : '' }}</p>
              <p class="diary-excerpt" v-else>暂无内容</p>

              <!-- 评分区域 -->
              <div class="diary-rating">
                <el-rate
                  v-model="diary.avgRating || 0"
                  disabled
                  show-score
                  text-color="#ff9900"
                  score-template=""
                ></el-rate>
              </div>

              <!-- 图片展示区域 -->
              <div class="diary-media" v-if="diary.images && diary.images.length">
                <img
                  v-for="(img, index) in diary.images.slice(0, 2)"
                  :key="index"
                  :src="getFullImageUrl(img)"
                  class="diary-image"
                  @error="handleImageError"
                >
                <div v-if="diary.images.length > 2" class="more-images">
                  <span>+{{ diary.images.length - 2 }}</span>
                </div>
              </div>

              <!-- 视频展示区域 -->
              <div class="diary-media video-container" v-if="diary.video">
                <video
                  controls
                  class="diary-video"
                  :src="getFullVideoUrl(diary.video)"
                  @error="handleVideoError"
                ></video>
              </div>
            </div>

            <div class="diary-footer">
              <div class="diary-stats">
                <div class="stats-row">
                  <div class="stat-item" @click="handleLike(diary)">
                    <el-icon class="up-icon" :class="{ 'liked-icon': diary.isLiked }"><CaretTop /></el-icon>
                    <span>{{ Number(diary.likes_count || diary.likes || 0) }}</span>
                  </div>
                  <div class="stat-item" @click="handleFavorite(diary)">
                    <el-icon :class="{ 'favorited-icon': diary.isFavorited }"><Star /></el-icon>
                    <span>{{ Number(diary.favorites_count || diary.favorites || 0) }}</span>
                  </div>
                  <div class="stat-item">
                    <el-icon><Message /></el-icon>
                    <span>{{ Number(diary.comments_count || diary.commentsCount || 0) }}</span>
                  </div>
                  <div class="stat-item">
                    <el-icon><View /></el-icon>
                    <span>{{ Number(diary.popularity || diary.views || 0) }}</span>
                  </div>
                </div>
              </div>
              <div class="rating-stars">
                <el-rate
                  :model-value="diary.avgRating || 0"
                  disabled
                  show-score
                  text-color="#ff9900"
                  score-template="{value}"
                ></el-rate>
                <el-button type="primary" class="read-more-btn" @click="handleViewClick(diary)">
                  阅读全文
                </el-button>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </div>

    <!-- 空状态 -->
    <div class="empty-state" v-else>
      <el-empty :description="searchQuery ? '没有找到匹配的游记' : '暂无游记，快来发布第一条吧！'">
        <template #empty>
          <el-button type="primary" @click="handlePostClick" v-if="!searchQuery">
            <el-icon><Plus /></el-icon> 发布游记
          </el-button>
          <el-button @click="clearSearch" v-else>
            清除搜索
          </el-button>
        </template>
      </el-empty>
    </div>

    <!-- 发布旅游日记对话框 -->
    <el-dialog
      v-model="postDialogVisible"
      title="发布旅行游记"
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

        <el-form-item label="标签" prop="tags">
          <!-- 自定义标签选择器 -->
          <div class="custom-tag-selector">
            <div class="tag-input-container">
              <input
                type="text"
                v-model="tagInput"
                @keyup.enter="addCustomTag"
                placeholder="添加我的标签..."
                class="tag-input"
              />
              <el-button type="primary" size="small" @click="addCustomTag">添加</el-button>
            </div>

            <div class="tag-options">
              <p class="tag-section-title">选择预设标签:</p>
              <div class="preset-tags">
                <el-tag
                  v-for="item in tagOptions"
                  :key="item.value"
                  class="preset-tag"
                  @click="addPresetTag(item.value)"
                  :class="{ 'selected': newDiary.tags.includes(item.value) }"
                  effect="light"
                >
                  {{ item.label }}
                </el-tag>
              </div>
            </div>

            <div class="selected-tags" v-if="newDiary.tags && newDiary.tags.length > 0">
              <p class="tag-section-title">已选标签:</p>
              <div class="tags-container">
                <el-tag
                  v-for="tag in newDiary.tags"
                  :key="tag"
                  closable
                  @close="removeTag(tag)"
                  effect="light"
                  type="info"
                  class="selected-tag"
                >
                  {{ tag }}
                </el-tag>
              </div>
            </div>
          </div>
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
            ref="uploadRef"
          >
            <template #default>
              <el-icon><Plus /></el-icon>
              <div class="el-upload__text">点击上传</div>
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
            <div v-if="!newDiary.video" class="video-upload-button" @click="triggerVideoUpload">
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

        <el-form-item label="隐私设置">
          <el-radio-group v-model="newDiary.privacy">
            <el-radio :label="'public'">公开</el-radio>
            <el-radio :label="'private'">私密</el-radio>
          </el-radio-group>
          <div class="privacy-tip">
            <span v-if="newDiary.privacy === 'public'">公开的游记所有人可见</span>
            <span v-else>私密的游记仅自己可见</span>
          </div>
        </el-form-item>
      </el-form>

      <template #footer>
        <span class="dialog-footer">
          <el-button @click="cancelPost">取消</el-button>
          <el-button type="primary" @click="handlePostSubmit" :loading="submitting">发布游记</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { Plus, Message, Star, View, CaretTop, Search, Delete, InfoFilled, VideoCamera } from '@element-plus/icons-vue'
import { format } from 'date-fns'
import { ElMessage, ElMessageBox, ElImageViewer } from 'element-plus'
import { useRouter } from 'vue-router'
import { article as articleApi, location as locationApi, upload as uploadApi } from '@/api/articles'
import axios from 'axios'

const router = useRouter()

// 搜索和筛选相关
const searchQuery = ref('')
const sortOption = ref('latest') // 默认按最新发布排序

// 文章列表数据
const diaryList = ref([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

// 获取文章列表
const fetchArticles = async () => {
  loading.value = true;
  try {
    const params = {
      page: currentPage.value,
      size: pageSize.value,
      sort: sortOption.value === 'latest' ? 'created_at' :
            sortOption.value === 'heat' ? 'popularity' : 'evaluation',
      direction: 'desc'
    };

    console.log('获取文章列表，参数:', params);

    if (searchQuery.value) {
      // 如果有搜索关键词，使用搜索API
      console.log('使用搜索API，关键词:', searchQuery.value);
      const res = await articleApi.searchArticlesByTitle(searchQuery.value);
      console.log('搜索结果:', res);
      if (res.data && res.data.code === 0) {
        processArticles(res.data.data);
      } else {
        ElMessage.error(res.data?.message || '获取文章列表失败');
      }
    } else {
      // 否则获取所有文章
      console.log('获取所有文章');
      const res = await articleApi.getArticles(params);
      console.log('获取文章结果:', res);
      if (res.data && res.data.code === 0) {
        processArticles(res.data.data);
      } else {
        ElMessage.error(res.data?.message || '获取文章列表失败');
      }
    }
  } catch (error) {
    console.error('获取文章列表失败:', error);
    ElMessage.error('获取文章列表失败，请稍后重试');
    // 出错时设置空列表，不再使用模拟数据
    diaryList.value = [];
  } finally {
    loading.value = false;
  }
};

// 根据标题生成默认标签
const getDefaultTags = (title) => {
  // 如果标题包含某些关键词，返回相应的标签
  // 检查标题中是否包含地点关键词
  const locationKeywords = {
    '大学': ['大学', '文化古迹'],
    '公园': ['公园', '自然景观'],
    '动物园': ['动物园', '旅游景点'],
    '古建筑': ['古建筑', '文化古迹'],
    '古迹': ['文化古迹', '古建筑'],
    '自然': ['自然景观', '旅游景点'],
    '景点': ['旅游景点', '自然景观'],
    '游乐园': ['游乐园', '旅游景点'],
    '寺庙': ['寺庙', '文化古迹']
  }

  // 遍历地点关键词，检查标题中是否包含
  for (const [keyword, locationTags] of Object.entries(locationKeywords)) {
    if (title && title.toLowerCase().includes(keyword.toLowerCase())) {
      return locationTags
    }
  }

  // 如果没有匹配到关键词，返回一些通用标签
  return ['旅游景点', '自然景观']
}

// 处理从API获取的文章数据
const processArticles = (data) => {
  if (!data || !data.articles) {
    diaryList.value = [];
    total.value = 0;
    return;
  }

  console.log('处理文章数据:', data);
  total.value = data.total || data.articles.length;

  // 将API返回的文章数据转换为前端需要的格式
  diaryList.value = data.articles.map(article => {
    console.log('处理文章数据:', article);

    // 定义标签
    let tags = [];

    // 计算热度百分比 (0-100)
    const heat = article.popularity ? Math.min(Math.max(article.popularity, 0), 100) : 0;

    // 处理评分 (0-5)
    // 只有当有人评分时才显示评分
    const hasRatings = article.rating_count && article.rating_count > 0;
    // 评分可能是0-100的范围，需要转换为0-5
    let avgRating = 0;
    if (hasRatings && article.evaluation !== undefined) {
      // 如果评分是0-100范围，除以20转换为0-5
      if (article.evaluation > 5) {
        avgRating = Math.min(Math.max(article.evaluation / 20, 0), 5);
      } else {
        // 如果评分已经是0-5范围，直接使用
        avgRating = Math.min(Math.max(article.evaluation, 0), 5);
      }
    }

    // 处理图片
    let images = [];
    if (article.image_url) {
      // 如果是字符串，直接添加
      if (typeof article.image_url === 'string') {
        images.push(article.image_url);
      }
      // 如果是数组，添加所有图片
      else if (Array.isArray(article.image_url)) {
        images = [...article.image_url];
      }
    }

    // 确保所有计数字段都有值，并转换为数字类型
    // 尝试从多个可能的字段名获取数据
    let likes_count = 0;
    if (article.likes_count !== undefined) likes_count = parseInt(article.likes_count) || 0;
    else if (article.like_count !== undefined) likes_count = parseInt(article.like_count) || 0;
    else if (article.likes !== undefined) likes_count = parseInt(article.likes) || 0;

    let favorites_count = 0;
    if (article.favorites_count !== undefined) favorites_count = parseInt(article.favorites_count) || 0;
    else if (article.favorite_count !== undefined) favorites_count = parseInt(article.favorite_count) || 0;
    else if (article.favorites !== undefined) favorites_count = parseInt(article.favorites) || 0;

    let comments_count = 0;
    if (article.comments_count !== undefined) comments_count = parseInt(article.comments_count) || 0;
    else if (article.comment_count !== undefined) comments_count = parseInt(article.comment_count) || 0;
    else if (article.commentsCount !== undefined) comments_count = parseInt(article.commentsCount) || 0;

    let popularity = 0;
    if (article.popularity !== undefined) popularity = parseInt(article.popularity) || 0;
    else if (article.views !== undefined) popularity = parseInt(article.views) || 0;
    else if (article.view_count !== undefined) popularity = parseInt(article.view_count) || 0;

    // 获取文章统计数据
    const fetchArticleStats = async (articleId) => {
      try {
        // 获取点赞数
        const likeResponse = await axios.get(`http://localhost:5000/api/article_like/count/${articleId}`);
        if (likeResponse.data && likeResponse.data.code === 0) {
          likes_count = likeResponse.data.data.like_count;
        }

        // 获取评论数
        const commentResponse = await axios.get(`http://localhost:5000/api/article_comment/${articleId}`);
        if (commentResponse.data && commentResponse.data.code === 0) {
          comments_count = commentResponse.data.data.length;
        }

        // 获取收藏数
        const favoriteResponse = await axios.get(`http://localhost:5000/api/favorites/count/${articleId}`);
        if (favoriteResponse.data && favoriteResponse.data.code === 0) {
          favorites_count = favoriteResponse.data.data.count;
        }

        // 获取平均评分
        const ratingResponse = await axios.get(`http://localhost:5000/api/article_score/get_average_score/${articleId}`);
        if (ratingResponse.data && ratingResponse.data.code === 0) {
          const ratingData = ratingResponse.data.data;
          article.rating_count = ratingData.rating_count || 0;

          // 评分可能是0-100范围，需要转换为0-5
          if (ratingData.average_score !== undefined) {
            if (ratingData.average_score > 5) {
              article.evaluation = ratingData.average_score;
              article.avgRating = Math.min(Math.max(ratingData.average_score / 20, 0), 5);
            } else {
              article.evaluation = ratingData.average_score * 20; // 转换为0-100范围
              article.avgRating = ratingData.average_score;
            }
          }
        }

        // 检查当前用户是否已点赞
        const userId = localStorage.getItem('userId');
        if (userId) {
          const checkLikeResponse = await axios.post('http://localhost:5000/api/article_like/check', {
            user_id: userId,
            article_id: articleId
          });
          if (checkLikeResponse.data && checkLikeResponse.data.code === 0) {
            article.is_liked = checkLikeResponse.data.data.is_liked;
          }
        }

        // 检查当前用户是否已收藏
        if (userId) {
          const checkFavoriteResponse = await axios.post('http://localhost:5000/api/favorites/check', {
            user_id: userId,
            article_id: articleId
          });
          if (checkFavoriteResponse.data && checkFavoriteResponse.data.code === 0) {
            article.is_favorited = checkFavoriteResponse.data.data.is_favorite;
          }
        }

        console.log(`从API获取的统计数据 - 文章ID: ${articleId}, 点赞: ${likes_count}, 评论: ${comments_count}, 收藏: ${favorites_count}, 评分: ${article.avgRating}, 评分人数: ${article.rating_count}`);
      } catch (error) {
        console.error('获取文章统计数据失败:', error);
      }
    };

    // 异步获取统计数据，但不等待它完成
    if (article.article_id) {
      fetchArticleStats(article.article_id);
    }

    console.log(`计数字段原始值 - 点赞: ${article.likes_count || article.like_count || article.likes}, 收藏: ${article.favorites_count || article.favorite_count || article.favorites}, 评论: ${article.comments_count || article.comment_count || article.commentsCount}, 浏览: ${article.popularity || article.views || article.view_count}`);
    console.log(`计数字段处理后 - 点赞: ${likes_count}, 收藏: ${favorites_count}, 评论: ${comments_count}, 浏览: ${popularity}`);

    // 确保评分相关字段都有值
    const rating_count = article.rating_count || 0;

    // 打印调试信息
    console.log(`文章ID: ${article.article_id}, 点赞: ${likes_count}, 收藏: ${favorites_count}, 评论: ${comments_count}, 浏览: ${popularity}, 评分人数: ${rating_count}, 平均评分: ${avgRating}`);

    // 确保内容字段有值，并且不是空字符串
    let content = '暂无内容';

    // 检查各种可能的内容字段
    if (article.content && article.content.trim() !== '') {
      content = article.content;
    } else if (article.description && article.description.trim() !== '') {
      content = article.description;
    } else if (article.text && article.text.trim() !== '') {
      content = article.text;
    } else if (article.article_content && article.article_content.trim() !== '') {
      content = article.article_content;
    }

    // 打印原始数据，帮助调试
    console.log('原始文章数据:', JSON.stringify(article));
    console.log(`文章ID: ${article.article_id}, 内容: ${content.substring(0, 50)}...`);

    return {
      id: article.article_id,
      title: article.title,
      content: content,
      author: {
        username: article.username || '未知用户',
        avatar: article.user_avatar || require('@/assets/belog.jpg')
      },
      createTime: article.created_at || Date.now(),
      images: images,
      video: article.video_url || null,
      commentsCount: comments_count,
      comments_count: comments_count,
      likes: likes_count,
      likes_count: likes_count,
      favorites: favorites_count,
      favorites_count: favorites_count,
      views: popularity,
      popularity: popularity,
      heat: heat, // 热度百分比
      isLiked: article.is_liked || false,
      isFavorited: article.is_favorited || false,
      userRating: article.user_rating || 0,
      avgRating: avgRating, // 平均评分
      ratingCount: rating_count, // 评分人数
      tags: tags, // 标签
      location: article.location_name || '' // 地点名称
    };
  });

  console.log('处理后的文章列表:', diaryList.value);
};

// 表单引用
const diaryFormRef = ref(null)

// 发布相关状态
const postDialogVisible = ref(false)
const submitting = ref(false)
const newDiary = reactive({
  title: '',
  content: '',
  location: '',
  tags: [],
  images: [],
  video: null,
  videoUrl: '',
  privacy: 'public'
})

// 视频上传相关
const videoInput = ref(null)
const uploadRef = ref(null)

// 标签输入
const tagInput = ref('')

// 上传文件列表
const uploadFileList = ref([])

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

// 标签选项 - 与数据库中的地点类型关键词匹配
const tagOptions = [
  { value: '大学', label: '大学' },
  { value: '公园', label: '公园' },
  { value: '动物园', label: '动物园' },
  { value: '古建筑', label: '古建筑' },
  { value: '文化古迹', label: '文化古迹' },
  { value: '自然景观', label: '自然景观' },
  { value: '旅游景点', label: '旅游景点' },
  { value: '游乐园', label: '游乐园' },
  { value: '寺庙', label: '寺庙' }
]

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
      newDiary.images.push(e.target.result)
    }
  }
  reader.readAsDataURL(file.raw)
  return false // 阻止自动上传
}

// 移除图片
const handleImageRemove = (file) => {
  // 从newDiary.images数组中移除图片
  const index = newDiary.images.indexOf(file.url)
  if (index !== -1) {
    newDiary.images.splice(index, 1)
  }

  // 在实际应用中，如果图片已上传到服务器，这里应该调用API删除
  console.log('移除图片:', file)
}

// 时间格式化
const formatDate = (timestamp) => {
  if (!timestamp) return '';

  try {
    // 尝试将字符串转换为日期对象
    let date;
    if (typeof timestamp === 'string') {
      // 如果是ISO格式的字符串，直接使用
      if (timestamp.includes('T') || timestamp.includes('-')) {
        date = new Date(timestamp);
      } else {
        // 如果是数字字符串，转换为数字
        date = new Date(parseInt(timestamp));
      }
    } else {
      // 如果是数字，直接使用
      date = new Date(timestamp);
    }

    // 检查日期是否有效
    if (isNaN(date.getTime())) {
      console.error('无效的日期:', timestamp);
      return '未知日期';
    }

    // 获取当前时区偏移量（分钟）
    const timezoneOffset = date.getTimezoneOffset();

    // 创建一个新的日期对象，应用时区偏移
    const localDate = new Date(date.getTime() - timezoneOffset * 60000);

    // 打印调试信息
    console.log('原始时间戳:', timestamp);
    console.log('解析后的日期:', date.toString());
    console.log('时区偏移量（分钟）:', timezoneOffset);
    console.log('本地日期:', localDate.toString());

    // 格式化日期 - 使用本地时间
    return format(localDate, 'yyyy-MM-dd HH:mm');
  } catch (error) {
    console.error('日期格式化错误:', error, timestamp);
    return '未知日期';
  }
}

// 图片预览
const openImagePreview = (imageUrl) => {
  // 使用Element Plus的图片预览功能
  const imgViewer = new ElImageViewer({
    urlList: [imageUrl],
    zIndex: 3000,
    initialIndex: 0,
    onClose: () => {
      imgViewer.close()
    }
  })
}

// 获取完整图片URL
const getFullImageUrl = (url) => {
  if (!url) return require('@/assets/belog.jpg'); // 使用已有的图片作为替代

  // 如果已经是完整URL，直接返回
  if (url.startsWith('http://') || url.startsWith('https://')) {
    return url;
  }

  // 如果是相对路径，添加基础URL
  return `http://localhost:5000${url}`;
}

// 获取完整视频URL
const getFullVideoUrl = (url) => {
  if (!url) return '';

  // 如果已经是完整URL，直接返回
  if (url.startsWith('http://') || url.startsWith('https://')) {
    return url;
  }

  // 如果是相对路径，添加基础URL
  return `http://localhost:5000${url}`;
}

// 处理图片加载错误
const handleImageError = (e) => {
  console.error('图片加载失败:', e);
  e.target.src = require('@/assets/belog.jpg'); // 替换为已有的默认图片
}

// 处理视频加载错误
const handleVideoError = (e) => {
  console.error('视频加载失败:', e);
  const videoContainer = e.target.parentNode;
  if (videoContainer) {
    const errorMsg = document.createElement('div');
    errorMsg.className = 'video-error-message';
    errorMsg.textContent = '视频加载失败';
    videoContainer.appendChild(errorMsg);
    e.target.style.display = 'none';
  }
}

// 对话框控制
const handlePostClick = () => {
  postDialogVisible.value = true
}

// 取消发布
const cancelPost = () => {
  ElMessageBox.confirm(
    '确定要取消发布吗？已编辑的内容将不会保存。',
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '继续编辑',
      type: 'warning'
    }
  ).then(() => {
    postDialogVisible.value = false
    resetForm()
  }).catch(() => {
    // 用户选择继续编辑，不做任何操作
  })
}

// 添加自定义标签
const addCustomTag = () => {
  const tag = tagInput.value.trim()
  if (tag && !newDiary.tags.includes(tag)) {
    newDiary.tags.push(tag)
  }
  tagInput.value = '' // 清空输入框
}

// 添加预设标签
const addPresetTag = (tag) => {
  if (!newDiary.tags.includes(tag)) {
    newDiary.tags.push(tag)
  } else {
    // 如果已经选择了该标签，则移除它
    removeTag(tag)
  }
}

// 移除标签
const removeTag = (tag) => {
  const index = newDiary.tags.indexOf(tag)
  if (index !== -1) {
    newDiary.tags.splice(index, 1)
  }
}

// 视频上传处理
const handleVideoUpload = (event) => {
  const file = event.target.files[0]
  if (!file) return

  // 检查文件类型
  const isVideo = file.type.startsWith('video/')
  if (!isVideo) {
    ElMessage.error('只能上传视频文件!')
    return
  }

  // 检查文件大小
  const isLt50M = file.size / 1024 / 1024 < 50
  if (!isLt50M) {
    ElMessage.error('视频大小不能超过50MB!')
    return
  }

  // 保存文件引用
  newDiary.video = file

  // 创建预览URL
  newDiary.videoUrl = URL.createObjectURL(file)
}

// 触发视频上传
const triggerVideoUpload = () => {
  if (videoInput.value) {
    videoInput.value.click()
  }
}

// 移除视频
const removeVideo = () => {
  newDiary.video = null
  if (newDiary.videoUrl) {
    URL.revokeObjectURL(newDiary.videoUrl)
    newDiary.videoUrl = ''
  }
  if (videoInput.value) {
    videoInput.value.value = ''
  }
}

// 重置表单
const resetForm = () => {
  if (diaryFormRef.value) {
    diaryFormRef.value.resetFields()
  }
  newDiary.title = ''
  newDiary.content = ''
  newDiary.location = ''
  newDiary.tags = []
  newDiary.images = []
  newDiary.video = null
  newDiary.videoUrl = ''
  newDiary.privacy = 'public'

  // 重置标签输入
  tagInput.value = ''

  // 重置视频上传输入框
  if (videoInput.value) {
    videoInput.value.value = ''
  }

  // 重置图片上传组件
  if (uploadRef.value) {
    uploadRef.value.clearFiles()
  }

  // 清空上传文件列表
  uploadFileList.value = []
}

// 提交发布
const handlePostSubmit = () => {
  if (!diaryFormRef.value) return

  diaryFormRef.value.validate(async (valid) => {
    if (!valid) {
      ElMessage.error('请完善表单信息')
      return
    }

    // 开始提交
    submitting.value = true

    try {
      // 获取当前用户ID（实际应用中应从登录状态获取）
      const userId = localStorage.getItem('userId') || 1;

      // 准备文章数据
      const articleData = {
        user_id: userId,
        title: newDiary.title,
        content: newDiary.content,
        location_id: newDiary.location
      };

      // 如果有图片，先上传图片
      let imageUrls = [];
      if (newDiary.images.length > 0) {
        // 处理所有图片
        for (let i = 0; i < newDiary.images.length; i++) {
          try {
            // 获取图片数据
            const base64Data = newDiary.images[i];

            // 检查是否是base64数据
            if (!base64Data || !base64Data.startsWith('data:')) {
              console.error(`第 ${i+1} 张图片数据格式不正确`);
              continue;
            }

            // 将base64转换为Blob对象
            const byteString = atob(base64Data.split(',')[1]);
            const mimeString = base64Data.split(',')[0].split(':')[1].split(';')[0];
            const ab = new ArrayBuffer(byteString.length);
            const ia = new Uint8Array(ab);
            for (let j = 0; j < byteString.length; j++) {
              ia[j] = byteString.charCodeAt(j);
            }
            const blob = new Blob([ab], { type: mimeString });
            const file = new File([blob], `image_${Date.now()}_${i}.jpg`, { type: mimeString });

            // 上传图片
            console.log(`正在上传第 ${i+1}/${newDiary.images.length} 张图片...`);

            // 创建FormData对象
            const formData = new FormData();
            formData.append('image', file);

            // 直接使用axios上传
            const response = await axios.post('http://localhost:5000/api/uploads/article-images', formData, {
              headers: {
                'Content-Type': 'multipart/form-data'
              }
            });

            console.log('图片上传响应:', response);

            if (response.data && response.data.code === 0) {
              const imageUrl = response.data.data.url;
              imageUrls.push(imageUrl);
              console.log(`图片上传成功: ${imageUrl}`);
            } else {
              console.error('图片上传失败:', response);
              ElMessage.warning(`第 ${i+1} 张图片上传失败`);
            }
          } catch (error) {
            console.error(`第 ${i+1} 张图片上传失败:`, error);
            ElMessage.warning(`第 ${i+1} 张图片上传失败，将跳过该图片`);
          }
        }
      }

      // 如果成功上传了图片，添加到文章数据中
      if (imageUrls.length > 0) {
        articleData.image_url = imageUrls.length === 1 ? imageUrls[0] : imageUrls;
        console.log('添加到文章数据的图片:', articleData.image_url);
      }

      // 如果有视频，上传视频
      let videoUrl = null;
      if (newDiary.video) {
        try {
          console.log('开始上传视频...');
          console.log('视频文件:', newDiary.video);

          // 创建FormData对象
          const formData = new FormData();
          formData.append('video', newDiary.video);

          // 使用axios上传视频
          const response = await axios.post('http://localhost:5000/api/uploads/article-videos', formData, {
            headers: {
              'Content-Type': 'multipart/form-data'
            }
          });

          console.log('视频上传响应:', response);

          if (response.data && response.data.code === 0) {
            videoUrl = response.data.data.url;
            console.log('视频上传成功:', videoUrl);
          } else {
            throw new Error(response.data?.message || '视频上传失败');
          }
        } catch (error) {
          console.error('视频上传失败:', error);
          ElMessage.warning('视频上传失败，将只保存文字和图片内容');
        }
      }

      // 如果成功上传了视频，添加到文章数据中
      if (videoUrl) {
        articleData.video_url = videoUrl;
        console.log('添加到文章数据的视频:', videoUrl);
      }

      // 提交文章数据
      const res = await articleApi.addArticle(articleData);

      if (res.data.code === 0) {
        // 创建新游记对象（用于前端显示）
        const newDiaryObj = {
          id: res.data.data.article_id,
          title: newDiary.title,
          content: newDiary.content,
          author: {
            username: '当前用户',
            avatar: require('@/assets/belog.jpg')
          },
          createTime: Date.now(),
          images: imageUrls,
          video: videoUrl,
          commentsCount: 0,
          comments_count: 0,
          likes: 0,
          likes_count: 0,
          favorites: 0,
          favorites_count: 0,
          views: 1,
          popularity: 1,
          heat: 10, // 初始热度
          isLiked: false,
          isFavorited: false,
          userRating: 0,
          avgRating: 0,
          ratingCount: 0,
          location: locationOptions.value.find(item => item.value === newDiary.location)?.label || '',
          tags: newDiary.tags,
          privacy: newDiary.privacy
        };

        console.log('创建的新游记对象:', newDiaryObj);

        // 添加到列表开头
        diaryList.value.unshift(newDiaryObj);

        // 关闭对话框
        postDialogVisible.value = false;

        // 重置表单
        resetForm();

        // 显示成功消息
        ElMessage.success('游记发布成功');
      } else {
        ElMessage.error(res.data.message || '游记发布失败');
      }
    } catch (error) {
      console.error('游记发布失败:', error);
      ElMessage.error('游记发布失败，请稍后重试');
    } finally {
      // 结束提交状态
      submitting.value = false;
    }
  });
}

// 处理点赞
const handleLike = async (diary) => {
  try {
    console.log('点赞前状态:', diary.isLiked, '点赞数:', diary.likes, diary.likes_count);

    // 记录原始热度值
    const oldHeat = diary.heat;

    // 获取当前用户ID
    const userId = localStorage.getItem('userId');
    if (!userId) {
      ElMessage.warning('请先登录后再点赞');
      return;
    }

    // 更新前端状态
    diary.isLiked = !diary.isLiked;

    // 更新所有点赞计数字段
    const change = diary.isLiked ? 1 : -1;
    if (diary.likes !== undefined) diary.likes += change;
    if (diary.likes_count !== undefined) diary.likes_count += change;

    console.log('点赞后状态:', diary.isLiked, '点赞数:', diary.likes, diary.likes_count);

    // 更新热度
    updateHeat(diary);

    // 计算热度变化
    const heatChange = diary.heat - oldHeat;

    // 调用API更新点赞状态
    try {
      let response;
      if (diary.isLiked) {
        // 添加点赞
        response = await axios.post('http://localhost:5000/api/article_like', {
          user_id: userId,
          article_id: diary.id
        });
      } else {
        // 取消点赞
        response = await axios.post('http://localhost:5000/api/article_like/unlike', {
          user_id: userId,
          article_id: diary.id
        });
      }

      console.log('点赞API响应:', response);

      if (response.data && response.data.code === 0) {
        // 获取最新的点赞数
        const likeCountResponse = await axios.get(`http://localhost:5000/api/article_like/count/${diary.id}`);
        if (likeCountResponse.data && likeCountResponse.data.code === 0) {
          const newLikeCount = likeCountResponse.data.data.like_count;
          diary.likes = newLikeCount;
          diary.likes_count = newLikeCount;
          console.log('更新后的点赞数:', newLikeCount);
        }

        // 调用API更新文章人气
        await articleApi.updateArticlePopularity(diary.id);

        console.log('点赞API调用成功');
      } else {
        // API调用失败，回滚UI状态
        diary.isLiked = !diary.isLiked;
        if (diary.likes !== undefined) diary.likes -= change;
        if (diary.likes_count !== undefined) diary.likes_count -= change;
        updateHeat(diary);
        ElMessage.error(response.data?.message || '操作失败');
        return;
      }
    } catch (apiError) {
      console.error('点赞API调用失败:', apiError);
      // API调用失败，回滚UI状态
      diary.isLiked = !diary.isLiked;
      if (diary.likes !== undefined) diary.likes -= change;
      if (diary.likes_count !== undefined) diary.likes_count -= change;
      updateHeat(diary);
      ElMessage.error('操作失败，请稍后重试');
      return;
    }

    // 显示提示
    ElMessage({
      message: diary.isLiked
        ? `点赞成功${heatChange > 0 ? `，热度 +${heatChange}` : ''}`
        : `已取消点赞${heatChange < 0 ? `，热度 ${heatChange}` : ''}`,
      type: diary.isLiked ? 'success' : 'info',
      duration: 1500
    });
  } catch (error) {
    console.error('点赞操作失败:', error);
    // 恢复原状态
    diary.isLiked = !diary.isLiked;
    const change = diary.isLiked ? 1 : -1;
    if (diary.likes !== undefined) diary.likes += change;
    if (diary.likes_count !== undefined) diary.likes_count += change;
    updateHeat(diary);
    ElMessage.error('操作失败，请稍后重试');
  }
}

// 处理收藏
const handleFavorite = async (diary) => {
  try {
    // 获取当前用户ID
    const userId = localStorage.getItem('userId');
    if (!userId) {
      ElMessage.warning('请先登录后再收藏');
      return;
    }

    // 确保用户ID是数字类型
    const userIdNum = parseInt(userId, 10);
    if (!userIdNum || isNaN(userIdNum)) {
      console.error('无效的用户ID:', userId);
      ElMessage.warning('用户信息不完整，请重新登录');
      return;
    }

    // 确保文章ID是数字类型
    const articleId = parseInt(diary.id, 10);
    if (!articleId || isNaN(articleId)) {
      console.error('无效的文章ID:', diary.id);
      ElMessage.error('无法获取文章信息');
      return;
    }

    // 先检查是否已经收藏
    const checkResponse = await axios.post('http://localhost:5000/api/favorites/check', {
      user_id: userIdNum,
      article_id: articleId
    });

    console.log('检查收藏状态响应:', checkResponse);

    const isFavorited = checkResponse.data && checkResponse.data.code === 0 && checkResponse.data.data.is_favorite;

    try {
      let response;

      if (!isFavorited) {
        // 添加收藏
        response = await axios.post('http://localhost:5000/api/favorites/add', {
          user_id: userIdNum,
          article_id: articleId
        });

        console.log('收藏API响应:', response);

        if (response.data && response.data.code === 0) {
          // 显示提示
          ElMessage({
            message: '收藏成功',
            type: 'success',
            duration: 1500
          });

          // 刷新文章列表
          fetchArticles();
        } else {
          ElMessage.error(response.data?.message || '收藏失败');
        }
      } else {
        // 取消收藏
        response = await axios.post('http://localhost:5000/api/favorites/remove', {
          user_id: userIdNum,
          article_id: articleId
        });

        console.log('取消收藏API响应:', response);

        if (response.data && response.data.code === 0) {
          // 显示提示
          ElMessage({
            message: '已取消收藏',
            type: 'info',
            duration: 1500
          });

          // 刷新文章列表
          fetchArticles();
        } else {
          ElMessage.error(response.data?.message || '取消收藏失败');
        }
      }
    } catch (apiError) {
      console.error('收藏API调用失败:', apiError);
      ElMessage.error('操作失败，请稍后重试');
    }
  } catch (error) {
    console.error('收藏操作失败:', error);
    ElMessage.error('操作失败，请稍后重试');
  }
}

// 评分功能已移至详情页面

// 去除HTML标签的函数
const stripHtml = (html) => {
  if (!html) return '';
  // 创建一个临时div元素
  const tempDiv = document.createElement('div');
  // 设置div的innerHTML为传入的html字符串
  tempDiv.innerHTML = html;
  // 返回div的文本内容，这样就去除了所有HTML标签
  return tempDiv.textContent || tempDiv.innerText || '';
}

// 更新热度
const updateHeat = (diary) => {
  // 保存原始热度值，用于调试和比较
  const oldHeat = diary.heat

  // 热度计算公式：点赞数 * 0.4 + 收藏数 * 0.3 + 评论数 * 0.2 + 浏览量 * 0.01
  const baseScore = diary.likes * 0.4 + diary.favorites * 0.3 + diary.commentsCount * 0.2 + diary.views * 0.01

  // 如果用户评分，增加额外热度
  const ratingBonus = diary.userRating > 0 ? diary.userRating * 5 : 0

  // 计算最终热度，最高100
  const newHeat = Math.min(Math.round(baseScore + ratingBonus), 100)

  // 防止热度值异常波动
  if (newHeat < oldHeat) {
    // 如果是取消点赞/收藏/评分操作，允许热度下降，但最多下降一定值
    const isCancel =
      (diary.isLiked === false) ||
      (diary.isFavorited === false) ||
      (diary.userRating === 0);

    if (isCancel) {
      // 取消点赞：降低1-3点热度
      if (diary.isLiked === false) {
        diary.heat = Math.max(oldHeat - 3, newHeat);
        console.log('取消点赞，热度降低');
        return;
      }

      // 取消收藏：降低1-2点热度
      if (diary.isFavorited === false) {
        diary.heat = Math.max(oldHeat - 2, newHeat);
        console.log('取消收藏，热度降低');
        return;
      }

      // 取消评分：降低评分值 * 2的热度
      if (diary.userRating === 0) {
        // 假设之前的评分是3星（因为我们无法知道之前的具体评分）
        const previousRating = 3;
        diary.heat = Math.max(oldHeat - (previousRating * 2), newHeat);
        console.log('取消评分，热度降低');
        return;
      }
    } else if (oldHeat - newHeat > 10) {
      // 如果不是取消操作，但热度下降超过10点，限制下降幅度
      diary.heat = oldHeat - 10;
      console.log('热度下降幅度过大，已限制');
      return;
    }
  }

  // 更新热度值
  diary.heat = newHeat

  // 调试信息
  console.log(`热度更新: ${oldHeat} -> ${diary.heat}, 基础分: ${baseScore}, 评分加成: ${ratingBonus}`)
}



// 搜索处理
const handleSearch = () => {
  fetchArticles();
}

// 清除搜索
const clearSearch = () => {
  searchQuery.value = '';
  fetchArticles();
}

// 排序处理
const handleSort = () => {
  fetchArticles();
}

// 页面加载时获取文章列表
onMounted(() => {
  fetchArticles();

  // 获取地点列表
  locationApi.getAllLocations()
    .then(res => {
      if (res.data.code === 0 && res.data.data) {
        // 更新地点选项
        locationOptions.value = res.data.data.map(location => ({
          value: location.location_id,
          label: location.name
        }));
      }
    })
    .catch(err => {
      console.error('获取地点列表失败:', err);
    });
});

// 计算属性：根据搜索和排序条件过滤和排序日志列表
const displayedDiaryList = computed(() => {
  // 1. 先根据搜索条件过滤
  let result = diaryList.value

  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    result = result.filter(diary =>
      diary.title.toLowerCase().includes(query) ||
      diary.content.toLowerCase().includes(query)
    )
  }

  // 2. 再根据排序条件排序
  return result.slice().sort((a, b) => {
    if (sortOption.value === 'latest') {
      // 按发布时间排序（最新的在前面）
      return b.createTime - a.createTime
    } else if (sortOption.value === 'heat') {
      // 按热度排序（热度高的在前面）
      return b.heat - a.heat
    } else if (sortOption.value === 'rating') {
      // 按评分排序（评分高的在前面）
      return b.avgRating - a.avgRating
    }
    return 0
  })
})

// 查看详情
const handleViewClick = async (diary) => {
  try {
    console.log('点击阅读全文，日记ID:', diary.id);

    // 增加浏览量
    diary.views += 1;
    if (diary.popularity !== undefined) {
      diary.popularity += 1;
    }

    // 更新热度
    updateHeat(diary);

    // 调用API更新文章人气
    try {
      const response = await articleApi.updateArticlePopularity(diary.id);
      console.log('更新人气响应:', response);
    } catch (apiError) {
      console.error('API调用失败:', apiError);
    }

    // 跳转到详情页
    const detailPath = `/diary/detail/${diary.id}`;
    console.log('跳转到:', detailPath);
    router.push(detailPath);
  } catch (error) {
    console.error('处理阅读全文失败:', error);

    // 尝试直接跳转
    try {
      router.push(`/diary/detail/${diary.id}`);
    } catch (routerError) {
      console.error('路由跳转失败:', routerError);
      ElMessage.error('无法跳转到详情页，请稍后再试');
    }
  }
}
</script>

<style scoped>
.diary-community {
  padding: 30px;
  background-color: #f9fafc;
  min-height: calc(100vh - 60px);
}

.community-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  position: relative;
  padding-bottom: 1rem;
  border-bottom: 1px solid rgba(0, 0, 0, 0.05);
}

.community-header::after {
  content: '';
  position: absolute;
  bottom: -1px;
  left: 0;
  width: 100px;
  height: 3px;
  background: linear-gradient(90deg, #409EFF, #67C23A);
  border-radius: 3px;
}

.community-title {
  font-size: 2.4rem;
  color: #2c3e50;
  margin: 0;
  font-weight: 700;
  position: relative;
}

.community-actions {
  display: flex;
  gap: 1rem;
}

.publish-btn {
  background: linear-gradient(135deg, #409EFF, #67C23A);
  border: none;
  padding: 10px 20px;
  font-size: 15px;
  font-weight: 600;
  border-radius: 20px;
  box-shadow: 0 4px 10px rgba(64, 158, 255, 0.3);
  transition: all 0.3s ease;
}

.publish-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(64, 158, 255, 0.4);
  background: linear-gradient(135deg, #66b1ff, #85ce61);
}

.search-filter-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 1.5rem 0 2rem;
  flex-wrap: wrap;
  gap: 1.5rem;
  background-color: white;
  padding: 15px 20px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.search-box {
  width: 350px;
}

.search-box :deep(.el-input__wrapper) {
  border-radius: 20px;
  box-shadow: 0 0 0 1px rgba(64, 158, 255, 0.2) inset;
  transition: all 0.3s ease;
}

.search-box :deep(.el-input__wrapper:hover) {
  box-shadow: 0 0 0 1px rgba(64, 158, 255, 0.4) inset;
}

.search-box :deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 1px #409EFF inset !important;
}

.filter-options {
  display: flex;
  align-items: center;
  gap: 1.2rem;
}

.filter-label {
  color: #606266;
  font-size: 0.9rem;
  font-weight: 500;
}

.diary-list {
  margin-bottom: 2rem;
}

.diary-card {
  margin-bottom: 1.5rem;
  background-color: #fff !important;
  border-radius: 4px !important;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.1) !important;
  border: none !important;
  overflow: hidden;
  padding-bottom: 0 !important;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.diary-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1) !important;
}

.diary-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
  padding: 12px 16px 0;
}

.author-info {
  display: flex;
  align-items: center;
  gap: 0.8rem;
}

.author-avatar {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  object-fit: cover;
}

.author-name {
  font-size: 13px;
  margin: 0;
  font-weight: 500;
  color: #333;
}

.post-date {
  font-size: 12px;
  color: #999;
  display: block;
  margin-top: 2px;
}

.diary-content {
  padding: 0 16px;
  margin-bottom: 1rem;
}

.diary-title {
  font-size: 22px;
  font-weight: 700;
  margin: 0 0 12px;
  color: #2c3e50;
  line-height: 1.4;
  position: relative;
  padding-bottom: 8px;
}

.diary-title:after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 40px;
  height: 3px;
  background: linear-gradient(90deg, #409EFF, #67C23A);
  border-radius: 3px;
}

.diary-excerpt {
  color: #5a6a7f;
  font-size: 15px;
  line-height: 1.7;
  margin: 12px 0;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  line-clamp: 3;
  -webkit-box-orient: vertical;
  letter-spacing: 0.3px;
}

.diary-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 12px 0 15px;
}

.diary-tag {
  font-size: 12px !important;
  padding: 2px 10px !important;
  height: 24px !important;
  line-height: 20px !important;
  border-radius: 12px !important;
  background-color: rgba(64, 158, 255, 0.1) !important;
  color: #409EFF !important;
  border: none !important;
  transition: all 0.3s ease;
}

.diary-tag:hover {
  background-color: rgba(64, 158, 255, 0.2) !important;
  transform: translateY(-2px);
}

.diary-media {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
  margin: 15px 0;
  overflow: hidden;
  border-radius: 8px;
}

.diary-image {
  width: 100%;
  height: 180px;
  object-fit: cover;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.4s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.diary-image:hover {
  transform: scale(1.03);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.more-images {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 180px;
  background-color: rgba(0, 0, 0, 0.6);
  color: white;
  font-size: 1.5rem;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  letter-spacing: 1px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
}

.more-images:hover {
  background-color: rgba(0, 0, 0, 0.7);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.diary-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 16px;
  border-top: 1px solid #f0f0f0;
  margin-top: 8px;
  background-color: #fafafa;
}

.diary-stats {
  display: flex;
  align-items: center;
}

.stats-row {
  display: flex;
  align-items: center;
  gap: 16px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 4px;
  color: #999;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s;
}

.stat-item:hover {
  color: #409EFF;
}

.active-stat {
  color: #409EFF;
}

.active-icon {
  color: #409EFF;
}

.liked-icon {
  color: #F56C6C !important;
}

.favorited-icon {
  color: #E6A23C !important;
}

.stat-count {
  font-weight: 500;
}

.stat-label {
  font-size: 12px;
  color: #999;
}

.heat-indicator {
  display: flex;
  align-items: center;
  gap: 5px;
  margin-left: 10px;
}

.heat-progress {
  width: 60px;
  margin-left: 5px;
}

.diary-actions {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-left: auto;
}

.rating-stars {
  display: flex;
  align-items: center;
  gap: 10px;
}

.read-more-btn {
  font-size: 13px;
  padding: 4px 12px;
  border-radius: 4px;
  background-color: #1890ff;
  border-color: #1890ff;
  color: #fff;
  margin-left: auto;
  transition: all 0.3s ease;
}

.read-more-btn:hover {
  background-color: #40a9ff;
  border-color: #40a9ff;
}

.rating-display {
  display: flex;
  align-items: center;
  gap: 0.8rem;
}

.rating-count {
  font-size: 14px;
  color: #606266;
  font-weight: 500;
}

.diary-rating {
  margin: 12px 0;
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  background-color: rgba(255, 153, 0, 0.05);
  padding: 8px 12px;
  border-radius: 8px;
  border-left: 3px solid #ff9900;
}

.read-more-btn {
  margin-left: auto;
}

.empty-state {
  text-align: center;
  padding: 4rem 0;
  background-color: white;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  margin: 2rem 0;
}

.empty-state :deep(.el-empty__image) {
  width: 180px;
  height: 180px;
}

.empty-state :deep(.el-empty__description) {
  margin-top: 20px;
  font-size: 16px;
  color: #606266;
}

.pagination-container {
  display: flex;
  justify-content: center;
  margin-top: 2rem;
  margin-bottom: 2rem;
}

.pagination-container :deep(.el-pagination) {
  padding: 15px 20px;
  background-color: white;
  border-radius: 30px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.pagination-container :deep(.el-pagination.is-background .el-pager li:not(.is-disabled).is-active) {
  background-color: #409EFF;
  color: white;
  font-weight: bold;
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

.privacy-tip {
  margin-top: 5px;
  color: #909399;
  font-size: 12px;
}

/* 显示地点和标签 */
.diary-meta-info {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: 10px 0;
}

.diary-location {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #606266;
  font-size: 0.9rem;
}

.diary-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}

.diary-tag {
  padding: 2px 8px;
  background-color: #f0f2f5;
  color: #606266;
  border-radius: 12px;
  font-size: 0.8rem;
}

/* 自定义标签选择器样式 */
.custom-tag-selector {
  width: 100%;
}

.tag-input-container {
  display: flex;
  margin-bottom: 10px;
  gap: 10px;
}

.tag-input {
  flex: 1;
  padding: 8px 12px;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  font-size: 14px;
}

.tag-section-title {
  font-size: 14px;
  color: #606266;
  margin: 10px 0 5px;
}

.preset-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 15px;
}

.preset-tag {
  cursor: pointer;
  transition: all 0.2s;
}

.preset-tag.selected {
  background-color: #409eff;
  color: white;
  border-color: #409eff;
}

.selected-tags {
  margin-top: 15px;
}

.tags-container {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.selected-tag {
  margin-right: 0;
}

/* 视频上传样式 */
.video-upload-container {
  width: 100%;
}

.video-upload-button {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  width: 200px;
  height: 120px;
  border: 1px dashed #d9d9d9;
  border-radius: 6px;
  cursor: pointer;
  transition: border-color 0.3s;
  background-color: #fafafa;
}

.video-upload-button:hover {
  border-color: #409eff;
}

.video-upload-button i {
  font-size: 28px;
  color: #8c939d;
  margin-bottom: 8px;
}

.video-upload-button span {
  font-size: 14px;
  color: #606266;
}

.video-preview {
  margin-top: 10px;
}

.preview-video {
  max-width: 100%;
  max-height: 300px;
  border-radius: 4px;
}

.video-container {
  margin: 15px 0;
  width: 100%;
  overflow: hidden;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  position: relative;
}

.diary-video {
  width: 100%;
  height: 240px;
  border-radius: 8px;
  background-color: #000;
  object-fit: cover;
  transition: all 0.3s ease;
}

.video-container:hover .diary-video {
  transform: scale(1.01);
}

.video-error-message {
  padding: 20px;
  background-color: #f8f9fa;
  color: #dc3545;
  text-align: center;
  border-radius: 4px;
  margin-top: 10px;
}

.video-actions {
  margin-top: 10px;
  display: flex;
  justify-content: flex-start;
}
</style>