<template>
  <div class="food-detail-container" v-loading="loading">
    <div class="back-button">
      <el-button type="primary" plain @click="goBack">
        <el-icon><ArrowLeft /></el-icon> 返回
      </el-button>
    </div>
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
          <div class="food-stats">
            <el-tag type="info" effect="plain">
              <i class="el-icon-view"></i> 浏览量: {{ foodData.view_count || 0 }}
            </el-tag>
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

              <h2>招牌菜品</h2>
              <div class="dishes-list" v-if="validDishes.length > 0">
                <div class="dish-item" v-for="(dish, index) in validDishes" :key="index">
                  <h3>{{ dish.name }}</h3>
                  <p class="dish-price">¥{{ dish.price }}</p>
                </div>
              </div>
              <p v-else>暂无菜品信息</p>

              <h2>菜品展示</h2>
              <div class="dish-gallery" v-if="foodData.dish_images && foodData.dish_images.length > 0">
                <div class="dish-gallery-item" v-for="(img, index) in foodData.dish_images" :key="index">
                  <el-image
                    :src="`http://localhost:5000${img}`"
                    :preview-src-list="foodData.dish_images.map(img => `http://localhost:5000${img}`)"
                    fit="cover"
                    class="dish-image"
                  />
                  <div class="dish-name" v-if="validDishes[index]">
                    {{ validDishes[index].name }}
                  </div>
                </div>
              </div>
              <p v-else>暂无菜品图片</p>
            </div>
          </el-tab-pane>
          <el-tab-pane label="用户评价">
            <div class="review-list">
              <div v-if="foodData.reviews && foodData.reviews.length > 0">
                <div class="review-card" v-for="review in foodData.reviews" :key="review.id">
                  <div class="review-header">
                    <img :src="review.user_avatar ? `http://localhost:5000${review.user_avatar}` : defaultAvatar" class="user-avatar" />
                    <div class="review-user-info">
                      <h4>{{ review.username || `用户${review.user_id}` }}</h4>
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
import { ref, onMounted, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { Star, StarFilled, ArrowLeft } from '@element-plus/icons-vue';
import {
  getFoodDetail,
  getFoodRecommendations,
  favoriteRestaurant,
  unfavoriteRestaurant,
  checkRestaurantFavorite,
  commentRestaurant,
  getRestaurantComments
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

// 计算属性：有效的菜品列表（过滤掉null和undefined）
const validDishes = computed(() => {
  if (!foodData.value || !foodData.value.dishes) {
    return [];
  }
  return foodData.value.dishes.filter(dish => dish);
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
    const restaurantId = route.params.id;
    const response = await getFoodDetail(restaurantId);

    if (response && response.code === 0 && response.data) {
      // 处理后端返回的数据
      const data = response.data;

      // 构建foodData对象
      foodData.value = {
        food_id: data.id,
        name: data.name,
        cuisine_type: data.cuisine_type,
        rating: data.rating || data.evaluation || 0,
        rating_count: data.rating_count || 0,
        view_count: data.number_of_view || 0,
        image_url: data.image_url ? `http://localhost:5000${data.image_url}` : defaultFoodImage,
        description: data.description || `${data.name}是一家提供${data.cuisine_type}的餐厅。`,
        features: data.features || '特色菜品丰富多样。',
        cooking_method: data.cooking_method || '采用传统烹饪方法。',
        region: '北京',
        average_price: data.average_price || 0,

        // 餐厅信息
        restaurants: [
          {
            id: data.id,
            name: data.name,
            address: data.address || '北京市',
            phone: data.phone || '010-12345678',
            average_price: data.average_price || 0,
            rating: data.rating || data.evaluation || 0
          }
        ],

        // 环境图片
        environment_images: data.environment_images || [],

        // 菜品图片
        dish_images: data.dish_images || [],

        // 菜品信息
        dishes: data.dishes || []
      };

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

    const response = await checkRestaurantFavorite({
      user_id: userId,
      restaurant_id: route.params.id
    });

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

    const restaurantId = route.params.id;
    let response;

    if (isFavorite.value) {
      response = await unfavoriteRestaurant({
        user_id: userId,
        restaurant_id: restaurantId
      });

      if (response && response.code === 0) {
        isFavorite.value = false;
        ElMessage.success('已取消收藏');
      }
    } else {
      response = await favoriteRestaurant({
        user_id: userId,
        restaurant_id: restaurantId
      });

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

    const response = await commentRestaurant({
      restaurant_id: route.params.id,
      user_id: userId,
      rating: userRating.value,
      content: newReview.value.content || `给了${userRating.value}星评价`
    });

    if (response && response.code === 0) {
      ElMessage.success('评分成功');
      ratingDialogVisible.value = false;
      // 重置评分和评论
      userRating.value = 0;
      newReview.value.content = '';
      // 刷新美食详情
      fetchFoodDetail();
      // 获取餐馆评论
      fetchRestaurantComments();
    } else {
      ElMessage.error(response?.message || '评分失败');
    }
  } catch (error) {
    console.error('提交评分出错:', error);
    ElMessage.error('评分失败，请稍后再试');
  }
};

// 提交评价
const submitReview = async () => {
  try {
    const userId = localStorage.getItem('userId');
    if (!userId) {
      ElMessage.warning('请先登录后再评价');
      return;
    }

    if (!newReview.value.content) {
      ElMessage.warning('请输入评价内容');
      return;
    }

    if (newReview.value.rating <= 0) {
      ElMessage.warning('请选择评分');
      return;
    }

    const response = await commentRestaurant({
      restaurant_id: route.params.id,
      user_id: userId,
      rating: newReview.value.rating,
      content: newReview.value.content
    });

    if (response && response.code === 0) {
      ElMessage.success('评价成功');
      // 重置评价表单
      newReview.value = {
        content: '',
        rating: 0
      };
      // 刷新美食详情
      fetchFoodDetail();
      // 获取餐馆评论
      fetchRestaurantComments();
    } else {
      ElMessage.error(response?.message || '评价失败');
    }
  } catch (error) {
    console.error('提交评价出错:', error);
    ElMessage.error('评价失败，请稍后再试');
  }
};

// 获取相关美食推荐
const fetchRelatedFoods = async () => {
  try {
    if (!foodData.value || !foodData.value.cuisine_type) {
      return;
    }

    // 获取相同菜系的其他餐馆
    const response = await getFoodRecommendations({
      cuisine_type: foodData.value.cuisine_type,
      limit: 5,
      sort_by: 'rating',
      order: 'desc'
    });

    if (response && response.code === 0 && response.data) {
      // 过滤掉当前餐馆
      const filteredData = response.data.filter(item => item.id !== parseInt(route.params.id));

      // 转换数据格式
      relatedFoods.value = filteredData.map(item => ({
        food_id: item.id,
        name: item.name,
        rating: item.evaluation || 0,
        image_url: item.image_url ? `http://localhost:5000${item.image_url}` : defaultFoodImage
      }));
    }
  } catch (error) {
    console.error('获取相关美食出错:', error);
  }
};

// 跳转到其他美食详情页
const goToFoodDetail = (foodId) => {
  router.push(`/food/detail/${foodId}`);
};

// 返回上一页
const goBack = () => {
  router.push('/food');
};

// 获取餐馆评论
const fetchRestaurantComments = async () => {
  try {
    const restaurantId = route.params.id;
    const response = await getRestaurantComments(restaurantId);

    if (response && response.code === 0 && response.data) {
      if (foodData.value) {
        foodData.value.reviews = response.data;
      }
    }
  } catch (error) {
    console.error('获取餐馆评论出错:', error);
  }
};

// 增加餐馆浏览量
const increaseViewCount = async () => {
  try {
    // 这里我们通过获取餐馆详情来增加浏览量
    // 后端会在获取餐馆详情时自动增加浏览量
    await getFoodDetail(route.params.id);
  } catch (error) {
    console.error('增加浏览量出错:', error);
  }
};

// 页面加载时获取数据
onMounted(() => {
  fetchFoodDetail();
  fetchRestaurantComments();
  increaseViewCount();
});
</script>

<style scoped>
.food-detail-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  position: relative;
}

.back-button {
  margin-bottom: 20px;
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
  margin-bottom: 10px;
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

.food-stats {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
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
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
  background-color: white;
  margin-bottom: 20px;
  transition: all 0.3s ease;
  border-left: 4px solid transparent;
}

.review-card:hover {
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.1);
  border-left: 4px solid #ff7e5f;
  transform: translateY(-3px);
}

.review-header {
  display: flex;
  align-items: center;
  margin-bottom: 15px;
}

.user-avatar {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  margin-right: 15px;
  object-fit: cover;
  border: 2px solid #f0f0f0;
  transition: all 0.3s ease;
}

.review-card:hover .user-avatar {
  border-color: #ff7e5f;
}

.review-user-info {
  flex: 1;
}

.review-user-info h4 {
  margin: 0 0 5px 0;
  font-size: 1.1rem;
  color: #333;
  font-weight: 600;
}

.review-date {
  color: #999;
  font-size: 0.9rem;
  margin-left: auto;
  padding-left: 15px;
}

.review-content {
  color: #444;
  line-height: 1.6;
  font-size: 1rem;
  padding-left: 65px;
}

.dishes-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 15px;
  margin: 15px 0;
}

.dish-item {
  background-color: #f9f9f9;
  border-radius: 8px;
  padding: 15px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.dish-item h3 {
  margin: 0 0 10px;
  font-size: 1.1rem;
  color: #333;
}

.dish-price {
  color: #e74c3c;
  font-weight: bold;
  margin: 0;
}

.dish-gallery {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
  margin: 15px 0;
}

.dish-gallery-item {
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}

.dish-gallery-item:hover {
  transform: translateY(-5px);
}

.dish-image {
  width: 100%;
  height: 180px;
  object-fit: cover;
}

.dish-name {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background-color: rgba(0, 0, 0, 0.7);
  color: white;
  padding: 8px 12px;
  font-size: 14px;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.add-review {
  margin-top: 40px;
  padding: 25px;
  border-radius: 12px;
  background-color: #fff;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
  border-top: 4px solid #ff7e5f;
  transition: all 0.3s ease;
}

.add-review:hover {
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.1);
}

.add-review h3 {
  margin-top: 0;
  margin-bottom: 20px;
  color: #333;
  font-size: 1.3rem;
  font-weight: 600;
}

.review-rating {
  display: flex;
  align-items: center;
  margin: 20px 0;
}

.review-rating span {
  margin-right: 15px;
  font-weight: 500;
  color: #555;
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