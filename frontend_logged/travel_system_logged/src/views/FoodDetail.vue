<template>
  <div class="food-detail-container" v-loading="loading">
    <template v-if="foodData">
      <div class="food-header">
        <div class="food-image">
          <img :src="foodData.image_url || defaultFoodImage" :alt="foodData.name" />
        </div>
        <div class="food-info">
          <h1>{{ foodData.name }}</h1>
          <div class="food-tags">
            <el-tag size="large" type="success">{{ foodData.cuisine_type }}</el-tag>
            <el-tag size="large" type="info">{{ foodData.region }}</el-tag>
          </div>
          <div class="food-rating">
            <el-rate v-model="foodData.rating" disabled text-color="#ff9900" />
            <span>{{ foodData.rating.toFixed(1) }}</span>
            <span class="rating-count">({{ foodData.rating_count || 0 }}人评分)</span>
          </div>
          <div class="food-actions">
            <el-button type="danger" @click="toggleFavorite">
              <el-icon>
                <component :is="isFavorite ? StarFilled : Star" />
              </el-icon>
              {{ isFavorite ? '取消收藏' : '收藏' }}
            </el-button>
            <el-button type="primary" @click="showRatingDialog">评分</el-button>
          </div>
        </div>
      </div>

      <div class="food-content">
        <el-tabs>
          <el-tab-pane label="美食介绍">
            <div class="food-description">
              <h2>简介</h2>
              <p>{{ foodData.description }}</p>

              <h2>特色</h2>
              <p>{{ foodData.features }}</p>

              <h2>制作方法</h2>
              <p>{{ foodData.cooking_method }}</p>
            </div>
          </el-tab-pane>
          <el-tab-pane label="推荐餐厅">
            <div class="restaurant-list">
              <div v-if="foodData.restaurants && foodData.restaurants.length > 0">
                <div class="restaurant-card" v-for="restaurant in foodData.restaurants" :key="restaurant.id">
                  <h3>{{ restaurant.name }}</h3>
                  <p><i class="el-icon-location"></i> {{ restaurant.address }}</p>
                  <p><i class="el-icon-phone"></i> {{ restaurant.phone }}</p>
                  <p><i class="el-icon-money"></i> 人均: {{ restaurant.average_price }}元</p>
                  <el-rate v-model="restaurant.rating" disabled></el-rate>
                </div>
              </div>
              <el-empty v-else description="暂无推荐餐厅信息" />
            </div>
          </el-tab-pane>
          <el-tab-pane label="用户评价">
            <div class="review-list">
              <div v-if="foodData.reviews && foodData.reviews.length > 0">
                <div class="review-card" v-for="review in foodData.reviews" :key="review.id">
                  <div class="review-header">
                    <img :src="review.user_avatar || defaultAvatar" class="user-avatar" />
                    <div class="review-user-info">
                      <h4>{{ review.username }}</h4>
                      <el-rate v-model="review.rating" disabled></el-rate>
                    </div>
                    <span class="review-date">{{ formatDate(review.created_at) }}</span>
                  </div>
                  <p class="review-content">{{ review.content }}</p>
                </div>
              </div>
              <el-empty v-else description="暂无用户评价" />

              <div class="add-review">
                <h3>添加评价</h3>
                <el-input
                  v-model="newReview.content"
                  type="textarea"
                  :rows="4"
                  placeholder="分享您对这道美食的看法..."
                ></el-input>
                <div class="review-rating">
                  <span>您的评分:</span>
                  <el-rate v-model="newReview.rating"></el-rate>
                </div>
                <el-button type="primary" @click="submitReview">提交评价</el-button>
              </div>
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>

      <div class="related-foods">
        <h2>相关美食推荐</h2>
        <div class="related-food-list">
          <div class="related-food-card" v-for="food in relatedFoods" :key="food.food_id" @click="goToFoodDetail(food.food_id)">
            <img :src="food.image_url || defaultFoodImage" :alt="food.name" />
            <div class="related-food-info">
              <h3>{{ food.name }}</h3>
              <el-rate v-model="food.rating" disabled></el-rate>
            </div>
          </div>
        </div>
      </div>
    </template>
    <el-empty v-else description="未找到美食信息" />

    <!-- 评分对话框 -->
    <el-dialog v-model="ratingDialogVisible" title="为美食评分" width="30%">
      <div class="rating-dialog-content">
        <h3>{{ foodData?.name }}</h3>
        <div class="dialog-rating">
          <span>您的评分:</span>
          <el-rate v-model="userRating" allow-half></el-rate>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="ratingDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="submitRating">提交</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { Star, StarFilled } from '@element-plus/icons-vue';
import {
  getFoodDetail,
  rateFood,
  favoriteFood,
  unfavoriteFood,
  checkFoodFavorite
} from '@/api/food';
import defaultFoodImage from '@/assets/forbidden_city.jpg';
import defaultAvatar from '@/assets/belog.jpg';

const route = useRoute();
const router = useRouter();
const loading = ref(false);
const foodData = ref(null);
const relatedFoods = ref([]);
const isFavorite = ref(false);
const ratingDialogVisible = ref(false);
const userRating = ref(0);
const newReview = ref({
  content: '',
  rating: 0
});

// 格式化日期
const formatDate = (dateString) => {
  if (!dateString) return '';
  const date = new Date(dateString);
  return date.toLocaleDateString('zh-CN');
};

// 获取美食详情
const fetchFoodDetail = async () => {
  loading.value = true;
  try {
    const foodId = route.params.id;
    const response = await getFoodDetail(foodId);

    if (response && response.code === 0 && response.data) {
      foodData.value = response.data;
      // 检查是否已收藏
      checkIfFavorite();
      // 获取相关美食推荐
      fetchRelatedFoods();
    } else {
      ElMessage.error('获取美食详情失败');
    }
  } catch (error) {
    console.error('获取美食详情出错:', error);
    ElMessage.error('获取美食详情出错');
  } finally {
    loading.value = false;
  }
};

// 检查是否已收藏
const checkIfFavorite = async () => {
  try {
    const userId = localStorage.getItem('userId');
    if (!userId) return;

    const response = await checkFoodFavorite(userId, route.params.id);
    isFavorite.value = response && response.code === 0 && response.data && response.data.is_favorite;
  } catch (error) {
    console.error('检查收藏状态出错:', error);
  }
};

// 切换收藏状态
const toggleFavorite = async () => {
  try {
    const userId = localStorage.getItem('userId');
    if (!userId) {
      ElMessage.warning('请先登录后再收藏');
      return;
    }

    const foodId = route.params.id;
    let response;

    if (isFavorite.value) {
      response = await unfavoriteFood(userId, foodId);
      if (response && response.code === 0) {
        isFavorite.value = false;
        ElMessage.success('已取消收藏');
      }
    } else {
      response = await favoriteFood(userId, foodId);
      if (response && response.code === 0) {
        isFavorite.value = true;
        ElMessage.success('收藏成功');
      }
    }
  } catch (error) {
    console.error('操作收藏出错:', error);
    ElMessage.error('操作失败，请稍后再试');
  }
};

// 显示评分对话框
const showRatingDialog = () => {
  const userId = localStorage.getItem('userId');
  if (!userId) {
    ElMessage.warning('请先登录后再评分');
    return;
  }
  ratingDialogVisible.value = true;
};

// 提交评分
const submitRating = async () => {
  try {
    const userId = localStorage.getItem('userId');
    if (!userId) {
      ElMessage.warning('请先登录后再评分');
      return;
    }

    if (userRating.value <= 0) {
      ElMessage.warning('请选择评分');
      return;
    }

    const response = await rateFood({
      food_id: route.params.id,
      user_id: userId,
      rating: userRating.value
    });

    if (response && response.code === 0) {
      ElMessage.success('评分成功');
      ratingDialogVisible.value = false;
      // 刷新美食详情
      fetchFoodDetail();
    } else {
      ElMessage.error(response?.message || '评分失败');
    }
  } catch (error) {
    console.error('提交评分出错:', error);
    ElMessage.error('评分失败，请稍后再试');
  }
};

// 提交评价
const submitReview = () => {
  ElMessage.info('评价功能正在开发中');
};

// 获取相关美食推荐
const fetchRelatedFoods = async () => {
  try {
    // 这里应该调用获取相关美食的API
    // 暂时使用模拟数据
    relatedFoods.value = [
      {
        food_id: 1,
        name: '麻婆豆腐',
        rating: 4.5,
        image_url: ''
      },
      {
        food_id: 2,
        name: '宫保鸡丁',
        rating: 4.3,
        image_url: ''
      },
      {
        food_id: 3,
        name: '水煮鱼',
        rating: 4.7,
        image_url: ''
      }
    ];
  } catch (error) {
    console.error('获取相关美食出错:', error);
  }
};

// 跳转到其他美食详情页
const goToFoodDetail = (foodId) => {
  router.push(`/food/detail/${foodId}`);
};

// 页面加载时获取数据
onMounted(() => {
  fetchFoodDetail();
});
</script>

<style scoped>
.food-detail-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.food-header {
  display: flex;
  margin-bottom: 30px;
  gap: 30px;
}

.food-image {
  width: 40%;
  height: 300px;
  overflow: hidden;
  border-radius: 8px;
}

.food-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.food-info {
  flex: 1;
}

.food-info h1 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 2rem;
}

.food-tags {
  margin-bottom: 15px;
}

.food-tags .el-tag {
  margin-right: 10px;
}

.food-rating {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.food-rating span {
  margin-left: 10px;
  color: #ff9900;
  font-weight: bold;
}

.rating-count {
  color: #999 !important;
  font-weight: normal !important;
  font-size: 0.9rem;
}

.food-actions {
  margin-top: 30px;
}

.food-actions .el-button {
  margin-right: 15px;
}

.food-content {
  margin-bottom: 30px;
}

.food-description h2 {
  margin-top: 20px;
  margin-bottom: 10px;
  font-size: 1.5rem;
  color: #333;
}

.food-description p {
  line-height: 1.6;
  color: #666;
}

.restaurant-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.restaurant-card {
  padding: 15px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  background-color: white;
}

.restaurant-card h3 {
  margin-top: 0;
  margin-bottom: 10px;
}

.restaurant-card p {
  margin: 5px 0;
  color: #666;
}

.review-list {
  margin-top: 20px;
}

.review-card {
  padding: 15px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  background-color: white;
  margin-bottom: 15px;
}

.review-header {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
}

.user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  margin-right: 10px;
}

.review-user-info {
  flex: 1;
}

.review-user-info h4 {
  margin: 0;
  font-size: 1rem;
}

.review-date {
  color: #999;
  font-size: 0.9rem;
}

.review-content {
  color: #333;
  line-height: 1.5;
}

.add-review {
  margin-top: 30px;
  padding: 20px;
  border-radius: 8px;
  background-color: #f9f9f9;
}

.add-review h3 {
  margin-top: 0;
  margin-bottom: 15px;
}

.review-rating {
  display: flex;
  align-items: center;
  margin: 15px 0;
}

.review-rating span {
  margin-right: 10px;
}

.related-foods {
  margin-top: 30px;
}

.related-foods h2 {
  margin-bottom: 20px;
  font-size: 1.8rem;
}

.related-food-list {
  display: flex;
  overflow-x: auto;
  gap: 20px;
  padding-bottom: 10px;
}

.related-food-card {
  min-width: 200px;
  max-width: 250px;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: transform 0.3s;
}

.related-food-card:hover {
  transform: translateY(-5px);
}

.related-food-card img {
  width: 100%;
  height: 150px;
  object-fit: cover;
}

.related-food-info {
  padding: 10px;
}

.related-food-info h3 {
  margin: 0 0 10px 0;
  font-size: 1rem;
}

.rating-dialog-content {
  text-align: center;
}

.dialog-rating {
  margin: 20px 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dialog-rating span {
  margin-right: 10px;
}
</style>