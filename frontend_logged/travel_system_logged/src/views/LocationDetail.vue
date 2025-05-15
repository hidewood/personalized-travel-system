<template>
  <div class="location-detail-container" v-loading="isLoading">
    <div v-if="!isLoading && location" class="location-content">
      <!-- 顶部导航栏 -->
      <div class="top-nav">
        <el-button @click="goBack" icon="Back" plain>返回</el-button>
      </div>

      <!-- 景点基本信息 -->
      <div class="location-header">
        <div class="location-image-container">
          <img :src="locationImage" alt="景点图片" class="location-image" />
        </div>
        <div class="location-info">
          <h1 class="location-name">{{ location.name }}</h1>
          <div class="location-meta">
            <div class="rating-section">
              <span class="rating-value">⭐ {{ location.evaluation }}</span>
              <span class="rating-count">({{ location.popularity }} 人气)</span>
            </div>
            <div class="tags">
              <span v-for="(tag, index) in locationTags" :key="index" class="tag">
                {{ tag }}
              </span>
            </div>
          </div>
          <div class="location-address">
            <el-icon><Location /></el-icon>
            <span>{{ location.address }}</span>
          </div>
        </div>
      </div>

      <!-- 详细信息 -->
      <div class="location-details">
        <el-tabs>
          <el-tab-pane label="景点介绍">
            <div class="description-section">
              <h3>景点介绍</h3>
              <p v-if="location.description">{{ location.description }}</p>
              <p v-else>暂无详细介绍</p>
            </div>

            <!-- 景点评分区域 -->
            <div class="rating-section">
              <h3>为景点评分</h3>
              <div class="rating-content">
                <div class="rating-stars">
                  <span class="rating-label">您的评分：</span>
                  <el-rate
                    v-model="userRating"
                    :colors="['#FFCDD2', '#FF5722', '#E53935']"
                    :show-text="true"
                    :texts="['1分', '2分', '3分', '4分', '5分']"
                  ></el-rate>
                </div>
                <el-button type="primary" @click="submitRating" :disabled="!userRating">提交评分</el-button>
              </div>
              <p class="rating-tip">您的评分将帮助其他用户了解这个景点的质量</p>
            </div>
          </el-tab-pane>
          <el-tab-pane label="基本信息">
            <div class="info-section">
              <h3>基本信息</h3>
              <ul class="info-list">
                <li>
                  <span class="info-label">景点名称:</span>
                  <span class="info-value">{{ location.name }}</span>
                </li>
                <li>
                  <span class="info-label">景点类型:</span>
                  <span class="info-value">{{ getLocationType(location.type) }}</span>
                </li>
                <li>
                  <span class="info-label">景点地址:</span>
                  <span class="info-value">{{ location.address }}</span>
                </li>
                <li>
                  <span class="info-label">人气指数:</span>
                  <span class="info-value">{{ location.popularity }}</span>
                </li>
                <li>
                  <span class="info-label">评分:</span>
                  <span class="info-value">{{ location.evaluation }}</span>
                </li>
                <li>
                  <span class="info-label">关键词:</span>
                  <span class="info-value">{{ location.keyword }}</span>
                </li>
              </ul>
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>
    </div>

    <!-- 加载失败提示 -->
    <el-empty v-if="!isLoading && !location" description="无法获取景点信息">
      <el-button @click="goBack">返回</el-button>
    </el-empty>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { ElButton, ElTabs, ElTabPane, ElEmpty, ElIcon, vLoading, ElMessage } from 'element-plus';
import { Location } from '@element-plus/icons-vue';
import { getLocationDetail } from '@/api/location';
import forbiddenCityImg from '@/assets/forbidden_city.jpg';
import axios from 'axios';
import { getCurrentUser } from '@/api/auth';

const route = useRoute();
const router = useRouter();
const isLoading = ref(true);
const location = ref(null);
const userRating = ref(0);
const currentUser = ref(null);

// 计算属性：景点标签
const locationTags = computed(() => {
  if (!location.value || !location.value.keyword) return [];
  return location.value.keyword.split(',').map(tag => tag.trim());
});

// 计算属性：景点图片
const locationImage = computed(() => {
  if (!location.value) return '';

  // 构建完整的图片URL
  if (location.value.image_url && location.value.image_url.startsWith('/uploads')) {
    return `http://localhost:5000${location.value.image_url}`;
  } else if (location.value.location_id) {
    // 尝试使用基于ID的图片路径
    return `http://localhost:5000/uploads/locations/${location.value.location_id}.jpg`;
  } else {
    return forbiddenCityImg;
  }
});

// 获取景点类型名称
const getLocationType = (type) => {
  const types = {
    0: '学校',
    1: '景点'
  };
  return types[type] || '未知';
};

// 返回上一页
const goBack = () => {
  router.back();
};

// 获取景点详情
const fetchLocationDetail = async () => {
  isLoading.value = true;
  try {
    const locationId = route.params.id;
    if (!locationId) {
      ElMessage.error('景点ID无效');
      return;
    }

    const response = await getLocationDetail(locationId);
    if (response && response.data) {
      location.value = response.data;
    } else {
      ElMessage.error('获取景点详情失败');
    }
  } catch (error) {
    console.error('获取景点详情出错:', error);
    ElMessage.error('获取景点详情时发生错误');
  } finally {
    isLoading.value = false;
  }
};

// 提交评分
const submitRating = async () => {
  try {
    // 检查用户是否登录
    if (!currentUser.value) {
      const userResponse = await getCurrentUser();
      if (userResponse && userResponse.data) {
        currentUser.value = userResponse.data;
      } else {
        ElMessage.warning('请先登录后再评分');
        router.push('/login');
        return;
      }
    }

    // 提交评分
    const response = await axios.post('http://localhost:5000/api/locations/rate', {
      location_id: location.value.location_id,
      user_id: currentUser.value.id,
      rating: userRating.value
    });

    if (response.data.code === 0) {
      ElMessage.success('评分提交成功，感谢您的反馈！');

      // 更新当前页面的评分显示
      if (response.data.data && response.data.data.new_rating) {
        location.value.evaluation = response.data.data.new_rating;
      }
    } else {
      ElMessage.error(response.data.message || '评分提交失败');
    }
  } catch (error) {
    console.error('评分提交失败:', error);
    ElMessage.error('评分提交失败，请稍后重试');
  }
};

// 获取当前用户信息
const fetchCurrentUser = async () => {
  try {
    const response = await getCurrentUser();
    if (response && response.data) {
      currentUser.value = response.data;
    }
  } catch (error) {
    console.error('获取用户信息失败:', error);
  }
};

// 组件挂载时获取景点详情和用户信息
onMounted(() => {
  fetchLocationDetail();
  fetchCurrentUser();
});
</script>

<style scoped>
.location-detail-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.top-nav {
  margin-bottom: 20px;
}

.location-header {
  display: flex;
  margin-bottom: 30px;
  gap: 30px;
}

.location-image-container {
  flex: 0 0 40%;
}

.location-image {
  width: 100%;
  height: 300px;
  object-fit: cover;
  border-radius: 8px;
}

.location-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.location-name {
  margin: 0 0 15px 0;
  font-size: 28px;
  color: #333;
}

.location-meta {
  margin-bottom: 20px;
}

.rating-section {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 15px;
}

.rating-value {
  font-size: 18px;
  color: #ffd700;
}

.rating-count {
  color: #666;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 15px;
}

.tag {
  background-color: #f0f0f0;
  padding: 5px 12px;
  border-radius: 15px;
  font-size: 14px;
  color: #555;
}

.location-address {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #666;
  font-size: 16px;
}

.location-details {
  margin-top: 30px;
}

.description-section, .info-section {
  padding: 20px 0;
}

.description-section h3, .info-section h3 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 20px;
  color: #333;
}

.description-section p {
  line-height: 1.6;
  color: #555;
}

.info-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.info-list li {
  display: flex;
  margin-bottom: 12px;
  line-height: 1.5;
}

.info-label {
  flex: 0 0 100px;
  font-weight: bold;
  color: #666;
}

.info-value {
  flex: 1;
  color: #333;
}

/* 评分区域样式 */
.rating-section {
  margin-top: 30px;
  padding: 20px;
  background-color: #f9f9f9;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.05);
}

.rating-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin: 15px 0;
}

.rating-stars {
  display: flex;
  align-items: center;
  gap: 10px;
}

.rating-label {
  font-size: 16px;
  color: #555;
}

.rating-tip {
  font-size: 14px;
  color: #999;
  margin-top: 10px;
}
</style>
