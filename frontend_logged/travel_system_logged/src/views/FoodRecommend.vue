<template>
  <div class="food-recommend-container">
    <div class="banner">
      <h1>美食推荐</h1>
      <p>发现当地特色美食，品尝舌尖上的旅行</p>
    </div>

    <div class="filter-container">
      <el-tabs v-model="recommendationType" @tab-click="handleRecommendationTypeChange">
        <el-tab-pane label="智能推荐" name="smart"></el-tab-pane>
        <el-tab-pane label="热门美食" name="popularity"></el-tab-pane>
        <el-tab-pane label="高分美食" name="rating"></el-tab-pane>
        <el-tab-pane label="特色美食" name="special"></el-tab-pane>
      </el-tabs>

      <div class="search-box">
        <el-input
          v-model="searchKeyword"
          placeholder="搜索美食名称、菜系或地区"
          prefix-icon="Search"
          clearable
          @keyup.enter="handleSearch"
        />
        <el-button type="primary" @click="handleSearch">搜索</el-button>
      </div>

      <div class="filter-tags">
        <span class="filter-label">菜系筛选:</span>
        <el-check-tag
          v-for="tag in cuisineTypes"
          :key="tag.value"
          :checked="selectedCuisineTypes.includes(tag.value)"
          @change="(checked) => handleCuisineTypeChange(tag.value, checked)"
        >
          {{ tag.label }}
        </el-check-tag>
      </div>

      <div class="filter-tags">
        <span class="filter-label">地区筛选:</span>
        <el-check-tag
          v-for="tag in regions"
          :key="tag.value"
          :checked="selectedRegions.includes(tag.value)"
          @change="(checked) => handleRegionChange(tag.value, checked)"
        >
          {{ tag.label }}
        </el-check-tag>
      </div>
    </div>

    <div v-loading="loading" class="food-list">
      <template v-if="filteredFoods.length > 0">
        <div class="food-card" v-for="food in filteredFoods" :key="food.food_id" @click="goToFoodDetail(food.food_id)">
          <div class="food-image">
            <img :src="food.image_url || defaultFoodImage" :alt="food.name" />
          </div>
          <div class="food-info">
            <h3>{{ food.name }}</h3>
            <div class="food-tags">
              <el-tag size="small" type="success">{{ food.cuisine_type }}</el-tag>
              <el-tag size="small" type="info">{{ food.region }}</el-tag>
            </div>
            <div class="food-rating">
              <el-rate v-model="food.rating" disabled text-color="#ff9900" />
              <span>{{ food.rating.toFixed(1) }}</span>
            </div>
            <p class="food-description">{{ food.description }}</p>
          </div>
        </div>
      </template>
      <el-empty v-else description="暂无符合条件的美食" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import {
  getFoodRecommendations,
  getPopularFood,
  getSpecialFood,
  searchFood
} from '@/api/food';
import defaultFoodImage from '@/assets/forbidden_city.jpg';

const router = useRouter();
const loading = ref(false);
const allFoods = ref([]);
const filteredFoods = ref([]);
const recommendationType = ref('smart');
const searchKeyword = ref('');

// 菜系类型选项
const cuisineTypes = [
  { label: '川菜', value: 'sichuan' },
  { label: '粤菜', value: 'cantonese' },
  { label: '鲁菜', value: 'shandong' },
  { label: '苏菜', value: 'jiangsu' },
  { label: '浙菜', value: 'zhejiang' },
  { label: '闽菜', value: 'fujian' },
  { label: '湘菜', value: 'hunan' },
  { label: '徽菜', value: 'anhui' }
];

// 地区选项
const regions = [
  { label: '北京', value: 'beijing' },
  { label: '上海', value: 'shanghai' },
  { label: '广州', value: 'guangzhou' },
  { label: '成都', value: 'chengdu' },
  { label: '西安', value: 'xian' },
  { label: '杭州', value: 'hangzhou' },
  { label: '南京', value: 'nanjing' },
  { label: '重庆', value: 'chongqing' }
];

const selectedCuisineTypes = ref([]);
const selectedRegions = ref([]);

// 处理推荐类型变化
const handleRecommendationTypeChange = () => {
  fetchFoods();
};

// 处理菜系类型筛选变化
const handleCuisineTypeChange = (value, checked) => {
  if (checked) {
    selectedCuisineTypes.value.push(value);
  } else {
    const index = selectedCuisineTypes.value.indexOf(value);
    if (index !== -1) {
      selectedCuisineTypes.value.splice(index, 1);
    }
  }
  applyFilters();
};

// 处理地区筛选变化
const handleRegionChange = (value, checked) => {
  if (checked) {
    selectedRegions.value.push(value);
  } else {
    const index = selectedRegions.value.indexOf(value);
    if (index !== -1) {
      selectedRegions.value.splice(index, 1);
    }
  }
  applyFilters();
};

// 处理搜索
const handleSearch = () => {
  if (searchKeyword.value.trim()) {
    searchFoods();
  } else {
    fetchFoods();
  }
};

// 获取美食数据
const fetchFoods = async () => {
  loading.value = true;
  try {
    let response;
    const params = {
      limit: 50
    };

    // 获取用户ID
    const userId = localStorage.getItem('userId');

    switch (recommendationType.value) {
      case 'smart':
        // 智能推荐：根据用户登录状态选择不同的推荐方式
        if (userId) {
          // 用户已登录，使用个性化推荐
          response = await getFoodRecommendations({
            ...params,
            user_id: userId
          });
        } else {
          // 用户未登录，使用普通推荐
          response = await getPopularFood(params);
        }
        break;
      case 'popularity':
        response = await getPopularFood(params);
        break;
      case 'rating':
        response = await getFoodRecommendations({
          ...params,
          sort_by: 'rating'
        });
        break;
      case 'special':
        response = await getSpecialFood(params);
        break;
      default:
        response = await getPopularFood(params);
    }

    if (response.code === 0 && response.data) {
      allFoods.value = response.data.map(item => ({
        ...item,
        image_url: item.image_url ? `http://localhost:5000${item.image_url}` : defaultFoodImage
      }));
      applyFilters();
    } else {
      ElMessage.error('获取美食数据失败');
    }
  } catch (error) {
    console.error('获取美食数据出错:', error);
    ElMessage.error('获取美食数据出错');
  } finally {
    loading.value = false;
  }
};

// 搜索美食
const searchFoods = async () => {
  loading.value = true;
  try {
    const response = await searchFood({
      keyword: searchKeyword.value,
      cuisine_type: selectedCuisineTypes.value.join(','),
      region: selectedRegions.value.join(',')
    });

    if (response.code === 0 && response.data) {
      allFoods.value = response.data.map(item => ({
        ...item,
        image_url: item.image_url ? `http://localhost:5000${item.image_url}` : defaultFoodImage
      }));
      filteredFoods.value = [...allFoods.value];
    } else {
      ElMessage.error('搜索美食失败');
    }
  } catch (error) {
    console.error('搜索美食出错:', error);
    ElMessage.error('搜索美食出错');
  } finally {
    loading.value = false;
  }
};

// 应用筛选条件
const applyFilters = () => {
  filteredFoods.value = allFoods.value.filter(food => {
    // 筛选菜系
    if (selectedCuisineTypes.value.length > 0 && !selectedCuisineTypes.value.includes(food.cuisine_type)) {
      return false;
    }
    // 筛选地区
    if (selectedRegions.value.length > 0 && !selectedRegions.value.includes(food.region)) {
      return false;
    }
    return true;
  });
};

// 跳转到美食详情页
const goToFoodDetail = (foodId) => {
  router.push(`/food/detail/${foodId}`);
};

// 页面加载时获取数据
onMounted(() => {
  fetchFoods();
});
</script>

<style scoped>
.food-recommend-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.banner {
  text-align: center;
  margin-bottom: 30px;
  padding: 40px 0;
  background: linear-gradient(135deg, #ff7e5f, #feb47b);
  color: white;
  border-radius: 8px;
}

.banner h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.filter-container {
  margin-bottom: 20px;
  padding: 20px;
  background-color: #f9f9f9;
  border-radius: 8px;
}

.search-box {
  display: flex;
  margin-bottom: 15px;
}

.search-box .el-input {
  margin-right: 10px;
}

.filter-tags {
  margin-top: 15px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
}

.filter-label {
  margin-right: 10px;
  font-weight: bold;
}

.el-check-tag {
  margin: 0 5px 5px 0;
}

.food-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.food-card {
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
  cursor: pointer;
  background-color: white;
}

.food-card:hover {
  transform: translateY(-5px);
}

.food-image {
  height: 200px;
  overflow: hidden;
}

.food-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.food-info {
  padding: 15px;
}

.food-info h3 {
  margin-top: 0;
  margin-bottom: 10px;
  font-size: 1.2rem;
}

.food-tags {
  margin-bottom: 10px;
}

.food-tags .el-tag {
  margin-right: 5px;
}

.food-rating {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
}

.food-rating span {
  margin-left: 5px;
  color: #ff9900;
  font-weight: bold;
}

.food-description {
  color: #666;
  font-size: 0.9rem;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>