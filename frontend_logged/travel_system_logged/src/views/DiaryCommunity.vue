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
              <el-button
                type="text"
                icon="el-icon-more"
                class="more-button"
              ></el-button>
            </div>

            <div class="diary-content">
              <h2 class="diary-title">{{ diary.title }}</h2>

              <!-- 地点和标签信息 -->
              <div class="diary-meta-info" v-if="diary.location || (diary.tags && diary.tags.length)">
                <div class="diary-location" v-if="diary.location">
                  <el-icon><Location /></el-icon>
                  <span>{{ diary.location }}</span>
                </div>
                <div class="diary-tags" v-if="diary.tags && diary.tags.length">
                  <span class="diary-tag" v-for="(tag, index) in diary.tags" :key="index">
                    {{ tag }}
                  </span>
                </div>
              </div>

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
                <div class="stat-item" @click="handleLike(diary)">
                  <el-icon :class="{ 'active-icon': diary.isLiked }"><CaretTop /></el-icon>
                  <span>{{ diary.likes }}</span>
                </div>
                <div class="stat-item" @click="handleFavorite(diary)">
                  <el-icon :class="{ 'active-icon': diary.isFavorited }"><Star /></el-icon>
                  <span>{{ diary.favorites }}</span>
                </div>
                <div class="stat-item">
                  <el-icon><Message /></el-icon>
                  <span>{{ diary.commentsCount }}</span>
                </div>
                <div class="stat-item">
                  <el-icon><View /></el-icon>
                  <span>{{ diary.views }}</span>
                </div>
                <div class="heat-indicator">
                  <el-icon><Hot /></el-icon>
                  <el-progress
                    :percentage="diary.heat"
                    :color="getHeatColor(diary.heat)"
                    :show-text="false"
                    :stroke-width="8"
                    class="heat-progress"
                  ></el-progress>
                </div>
              </div>
              <div class="diary-actions">
                <el-rate
                  v-model="diary.userRating"
                  @change="handleRate(diary)"
                  :colors="['#FFCDD2', '#FF5722', '#E53935']"
                  text-color="#ff9900"
                  score-template="{value}"
                ></el-rate>
                <el-button type="primary" @click="handleViewClick(diary)">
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

    <!-- 发布游记对话框 -->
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
            <el-select
              v-model="newDiary.tags"
              multiple
              filterable
              allow-create
              default-first-option
              placeholder="请选择或创建标签"
              style="width: 100%"
            >
              <el-option
                v-for="item in tagOptions"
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
import { Plus, Message, Star, View, Hot, CaretTop, Search, Delete, InfoFilled, Location } from '@element-plus/icons-vue'
import { format } from 'date-fns'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useRouter } from 'vue-router'
import { article as articleApi, location as locationApi, upload as uploadApi } from '@/api/articles'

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

    if (searchQuery.value) {
      // 如果有搜索关键词，使用搜索API
      const res = await articleApi.searchArticlesByTitle(searchQuery.value);
      if (res.data.code === 0) {
        processArticles(res.data.data);
      } else {
        ElMessage.error(res.data.message || '获取文章列表失败');
      }
    } else {
      // 否则获取所有文章
      const res = await articleApi.getArticles(params);
      if (res.data.code === 0) {
        processArticles(res.data.data);
      } else {
        ElMessage.error(res.data.message || '获取文章列表失败');
      }
    }
  } catch (error) {
    console.error('获取文章列表失败:', error);
    ElMessage.error('获取文章列表失败，请稍后重试');

    // 如果API调用失败，使用模拟数据（仅用于开发测试）
    diaryList.value = [
      {
        id: 1,
        title: '云南大理古城漫游',
        content: '这次的大理之行让我深深着迷。大理古城位于云南省大理白族自治州大理市，是中国历史文化名城，也是著名的旅游胜地。古城始建于明洪武十五年（公元1382年），距今已有600多年历史。古城呈方形，东西宽约2公里，南北长约2公里，城墙高7.5米，厚6米，周长约6公里。古城内街道呈"棋盘式"格局，青石板铺就的街道纵横交错，形成了"一街三市四段八廓"的格局。古城内有许多历史遗迹和文化景观，如五华楼、大理文庙、大理古城博物馆等。此外，古城内还有许多特色小店、咖啡馆和酒吧，可以品尝到当地的特色美食和饮品。大理古城的夜景也非常美丽，灯光璀璨，古色古香的建筑在灯光的映衬下更显韵味。',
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
        likes: 156,
        favorites: 78,
        views: 1245,
        heat: 85,
        isLiked: false,
        isFavorited: false,
        userRating: 0,
        avgRating: 4.5,
        location: '大理',
        tags: ['风景', '文化', '古城']
      },
      {
        id: 2,
        title: '北京故宫一日游',
        content: '故宫，又名紫禁城，位于北京市中心，是明清两代的皇宫，也是世界上现存规模最大、保存最为完整的木质结构古建筑之一。故宫始建于明成祖永乐四年（1406年），永乐十八年（1420年）建成，占地面积约72万平方米，建筑面积约15万平方米，有大小宫殿七十多座，房屋九千余间。故宫分为外朝和内廷两部分，外朝以太和殿、中和殿、保和殿三大殿为中心，是皇帝举行大典和处理朝政的地方；内廷以乾清宫、交泰殿、坤宁宫后三宫为中心，是皇帝和后妃居住的地方。故宫的建筑布局严谨，体现了中国古代建筑的精髓，是中国古代宫廷建筑的典范。',
        author: {
          username: '历史爱好者',
          avatar: require('@/assets/belog.jpg')
        },
        createTime: Date.now() - 86400000 * 5,
        images: [
          require('@/assets/dali1.webp')
        ],
        commentsCount: 36,
        likes: 210,
        favorites: 95,
        views: 2300,
        heat: 92,
        isLiked: true,
        isFavorited: false,
        userRating: 4,
        avgRating: 4.7,
        location: '北京',
        tags: ['历史', '文化', '建筑']
      },
      {
        id: 3,
        title: '杭州西湖之旅',
        content: '西湖，位于浙江省杭州市西面，是中国大陆首批国家重点风景名胜区和中国十大风景名胜之一。西湖三面环山，面积约6.39平方千米，东西宽约2.8千米，南北长约3.2千米，绕湖一周近15千米。湖中被孤山、白堤、苏堤、杨公堤分隔，按面积大小分别为外西湖、西里湖、北里湖、小南湖及岳湖等五片水面，苏堤、白堤越过湖面，小瀛洲、湖心亭、阮公墩三个小岛鼎立于外西湖湖心，夕照山的雷峰塔与宝石山的保俶塔隔湖相映，由此形成了"一山、二塔、三岛、三堤、五湖"的基本格局。',
        author: {
          username: '自然风光控',
          avatar: require('@/assets/belog.jpg')
        },
        createTime: Date.now() - 86400000 * 10,
        images: [
          require('@/assets/dali2.webp')
        ],
        commentsCount: 18,
        likes: 98,
        favorites: 45,
        views: 876,
        heat: 65,
        isLiked: false,
        isFavorited: true,
        userRating: 5,
        avgRating: 4.2,
        location: '杭州',
        tags: ['风景', '摄影', '自然']
      }
    ];
  } finally {
    loading.value = false;
  }
};

// 处理从API获取的文章数据
const processArticles = (data) => {
  if (!data || !data.articles) {
    diaryList.value = [];
    total.value = 0;
    return;
  }

  total.value = data.total || data.articles.length;

  // 将API返回的文章数据转换为前端需要的格式
  diaryList.value = data.articles.map(article => {
    return {
      id: article.article_id,
      title: article.title,
      content: article.content || '',
      author: {
        username: article.username || '未知用户',
        avatar: article.user_avatar || require('@/assets/belog.jpg')
      },
      createTime: article.created_at ? new Date(article.created_at).getTime() : Date.now(),
      images: article.image_url ? [article.image_url] : [],
      commentsCount: 0, // 后端暂无评论功能
      likes: article.popularity || 0,
      favorites: 0, // 需要单独获取
      views: article.popularity || 0,
      heat: article.popularity || 0,
      isLiked: false, // 需要单独获取
      isFavorited: false, // 需要单独获取
      userRating: 0, // 需要单独获取
      avgRating: article.evaluation || 0,
      location: article.location_name || '',
      tags: [] // 后端暂无标签功能
    };
  });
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
  privacy: 'public'
})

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

// 标签选项
const tagOptions = [
  { value: '美食', label: '美食' },
  { value: '风景', label: '风景' },
  { value: '文化', label: '文化' },
  { value: '历史', label: '历史' },
  { value: '购物', label: '购物' },
  { value: '徒步', label: '徒步' },
  { value: '自驾', label: '自驾' },
  { value: '摄影', label: '摄影' },
  { value: '亲子', label: '亲子' },
  { value: '情侣', label: '情侣' }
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
  return format(new Date(timestamp), 'yyyy-MM-dd HH:mm')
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
  newDiary.privacy = 'public'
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
      let imageUrl = null;
      if (newDiary.images.length > 0) {
        // 这里我们只处理第一张图片，实际应用可能需要处理多张
        try {
          // 将base64转换为Blob对象
          const base64Data = newDiary.images[0];
          const byteString = atob(base64Data.split(',')[1]);
          const mimeString = base64Data.split(',')[0].split(':')[1].split(';')[0];
          const ab = new ArrayBuffer(byteString.length);
          const ia = new Uint8Array(ab);
          for (let i = 0; i < byteString.length; i++) {
            ia[i] = byteString.charCodeAt(i);
          }
          const blob = new Blob([ab], { type: mimeString });
          const file = new File([blob], `image_${Date.now()}.jpg`, { type: mimeString });

          // 上传图片
          const uploadRes = await uploadApi.uploadArticleImage(file);
          if (uploadRes.data.code === 0) {
            imageUrl = uploadRes.data.data.url;
          }
        } catch (error) {
          console.error('图片上传失败:', error);
          ElMessage.warning('图片上传失败，将只保存文字内容');
        }
      }

      // 如果成功上传了图片，添加到文章数据中
      if (imageUrl) {
        articleData.image_url = imageUrl;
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
          images: imageUrl ? [imageUrl] : [],
          commentsCount: 0,
          likes: 0,
          favorites: 0,
          views: 1,
          heat: 10, // 初始热度
          isLiked: false,
          isFavorited: false,
          userRating: 0,
          avgRating: 0,
          location: locationOptions.value.find(item => item.value === newDiary.location)?.label || '',
          tags: newDiary.tags,
          privacy: newDiary.privacy
        };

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
    // 记录原始热度值
    const oldHeat = diary.heat;

    // 更新前端状态
    diary.isLiked = !diary.isLiked;
    diary.likes += diary.isLiked ? 1 : -1;

    // 更新热度
    updateHeat(diary);

    // 计算热度变化
    const heatChange = diary.heat - oldHeat;

    // 调用API更新文章人气
    await articleApi.updateArticlePopularity(diary.id);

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
    diary.likes -= diary.isLiked ? 1 : -1;
    updateHeat(diary);
    ElMessage.error('操作失败，请稍后重试');
  }
}

// 处理收藏
const handleFavorite = async (diary) => {
  try {
    // 获取当前用户ID（实际应用中应从登录状态获取）
    const userId = localStorage.getItem('userId') || 1;

    // 记录原始热度值
    const oldHeat = diary.heat;

    // 更新前端状态
    diary.isFavorited = !diary.isFavorited;
    diary.favorites += diary.isFavorited ? 1 : -1;

    // 更新热度
    updateHeat(diary);

    // 计算热度变化
    const heatChange = diary.heat - oldHeat;

    // 调用API添加或移除收藏
    if (diary.isFavorited) {
      await articleApi.addArticleFavorite(userId, diary.id);
    } else {
      await articleApi.removeArticleFavorite(userId, diary.id);
    }

    // 显示提示
    ElMessage({
      message: diary.isFavorited
        ? `收藏成功${heatChange > 0 ? `，热度 +${heatChange}` : ''}`
        : `已取消收藏${heatChange < 0 ? `，热度 ${heatChange}` : ''}`,
      type: diary.isFavorited ? 'success' : 'info',
      duration: 1500
    });
  } catch (error) {
    console.error('收藏操作失败:', error);
    // 恢复原状态
    diary.isFavorited = !diary.isFavorited;
    diary.favorites -= diary.isFavorited ? 1 : -1;
    updateHeat(diary);
    ElMessage.error('操作失败，请稍后重试');
  }
}

// 处理评分
const handleRate = (diary) => {
  ElMessageBox.confirm(
    `您确定要给《${diary.title}》评分 ${diary.userRating} 星吗？`,
    '评分确认',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    }
  ).then(async () => {
    try {
      // 获取当前用户ID（实际应用中应从登录状态获取）
      const userId = localStorage.getItem('userId') || 1;

      // 保存原热度
      const oldHeat = diary.heat;

      // 更新热度
      updateHeat(diary);

      // 计算热度变化
      const heatChange = diary.heat - oldHeat;

      // 调用API设置评分
      await articleApi.setArticleScore(userId, diary.id, diary.userRating);

      // 获取更新后的平均评分
      const res = await articleApi.getArticleAverageScore(diary.id);
      if (res.data.code === 0) {
        diary.avgRating = res.data.data.average_score;
      }

      // 显示提示
      ElMessage({
        message: `评分成功，感谢您的反馈！${heatChange > 0 ? ` 热度 +${heatChange}` : ''}`,
        type: 'success',
        duration: 1500
      });
    } catch (error) {
      console.error('评分操作失败:', error);
      ElMessage.error('评分失败，请稍后重试');
    }
  }).catch(() => {
    // 用户取消评分，恢复原值
    diary.userRating = 0;
  });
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

// 获取热度颜色
const getHeatColor = (heat) => {
  if (heat < 30) return '#909399' // 低热度：灰色
  if (heat < 60) return '#409EFF' // 中等热度：蓝色
  if (heat < 85) return '#E6A23C' // 高热度：橙色
  return '#F56C6C' // 非常热：红色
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
    // 增加浏览量
    diary.views += 1

    // 更新热度
    updateHeat(diary)

    // 调用API更新文章人气
    await articleApi.updateArticlePopularity(diary.id)

    // 跳转到详情页
    router.push(`/diary/detail/${diary.id}`)
  } catch (error) {
    console.error('更新浏览量失败:', error)
    // 仍然跳转到详情页
    router.push(`/diary/detail/${diary.id}`)
  }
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

.search-filter-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 1.5rem 0;
  flex-wrap: wrap;
  gap: 1rem;
}

.search-box {
  width: 300px;
}

.filter-options {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.filter-label {
  color: #606266;
  font-size: 0.9rem;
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
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 15px;
  padding-top: 15px;
  border-top: 1px solid #f0f0f0;
}

.diary-stats {
  display: flex;
  align-items: center;
  gap: 1.2rem;
  color: #666;
  flex-wrap: wrap;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 5px;
  cursor: pointer;
  transition: all 0.2s;
  padding: 5px 8px;
  border-radius: 15px;
}

.stat-item:hover {
  background-color: #f5f7fa;
  color: #409EFF;
}

.active-icon {
  color: #409EFF;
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
</style>