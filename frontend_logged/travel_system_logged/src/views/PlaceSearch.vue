<template>
  <div class="place-search">
    <!-- 搜索表单 -->
    <div class="search-controls">
      <div class="search-box">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="搜索场所名称..."
          @input="debouncedSearch"
          class="input-field"
        />
      </div>

      <!-- 分类筛选 -->
      <div class="filter-section">
        <select v-model="selectedCategory" class="filter-select">
          <option value="">所有分类</option>
          <option v-for="category in categories" :key="category" :value="category">
            {{ getCategoryName(category) }}
          </option>
        </select>

        <!-- 地区筛选 -->
        <select v-model="selectedRegion" class="filter-select">
          <option value="">所有地区</option>
          <option v-for="region in regions" :key="region" :value="region">
            {{ region }}
          </option>
        </select>
      </div>
    </div>

    <!-- 结果展示 -->
    <div class="results-container">
      <div v-if="loading" class="loading-indicator">
        <span class="loader"></span>
        正在加载...
      </div>

      <div v-else-if="filteredPlaces.length === 0" class="no-results">
        没有找到匹配的场所
      </div>

      <div v-else class="place-grid">
        <div
          v-for="place in filteredPlaces"
          :key="place.id"
          class="place-card"
          @click="showPlaceDetail(place)"
        >
          <img :src="place.Img" alt="场所图片" class="place-image" />
          <div class="place-details">
            <h3 class="place-name">{{ place.name }}</h3>
            <p class="place-address">{{ place.address }}</p>
            <div class="rating-section">
              <span class="rating-value">⭐ {{ place.rating }}</span>
              <span class="rating-count">({{ place.reviews }})</span>
            </div>
            <div class="tags">
              <span
                v-for="(tag, index) in place.tags"
                :key="index"
                class="tag"
              >
                {{ tag }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watchEffect } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import _ from 'lodash'

// 模拟数据
const places = ref([
  {
    id: 1,
    name: '故宫博物院',
    address: '北京市东城区景山前街4号',
    category: 'culture',
    region: '北京',
    rating: 4.8,
    reviews: 1250,
    tags: ['历史', '宫殿', '古迹'],
    Img: require('@/assets/forbidden_city.jpg')
  },
  {
    id: 2,
    name: '外滩观光隧道',
    address: '上海市黄浦区中山东一路',
    category: 'sightseeing',
    region: '上海',
    rating: 4.7,
    reviews: 980,
    tags: ['夜景', '网红打卡', '江景'],
    Img: require('@/assets/waitan.jpg')
  },
  {
    id: 3,
    name: '颐和园',
    address: '北京市海淀区新建宫门路19号',
    category: 'culture',
    region: '北京',
    rating: 4.9,
    reviews: 1560,
    tags: ['园林', '湖景', '历史'],
    Img: require('@/assets/Summer_Palace2.jpg') 
  },
  {
    id: 4,
    name: '上海迪士尼乐园',
    address: '上海市浦东新区申迪西路753号',
    category: 'sightseeing',
    region: '上海',
    rating: 4.6,
    reviews: 2100,
    tags: ['主题乐园', '亲子', '游乐设施'],
    Img: require('@/assets/Disney_Shanghai.jpg') 
  }
])

// 响应式状态
const searchQuery = ref('')
const selectedCategory = ref('')
const selectedRegion = ref('')
const loading = ref(false)
const router = useRouter()
const route = useRoute()

// 分类映射
const categories = ['culture', 'sightseeing', 'dining', 'shopping']
const regions = ['北京', '上海', '广州', '深圳']

// 计算属性：过滤结果
const filteredPlaces = computed(() => {
  return places.value.filter(place => {
    const matchesSearch = place.name.toLowerCase().includes(searchQuery.value.toLowerCase())
    const matchesCategory = !selectedCategory.value || place.category === selectedCategory.value
    const matchesRegion = !selectedRegion.value || place.region === selectedRegion.value
    return matchesSearch && matchesCategory && matchesRegion
  })
})

// 防抖搜索函数
const debouncedSearch = _.debounce(() => {
  router.push({
    path: '/search',
    query: { q: searchQuery.value }
  })
}, 300)

// 路由守卫处理查询参数
watchEffect(() => {
  if (route.query.q) {
    searchQuery.value = route.query.q
  }
})

// 导航到详情页
const showPlaceDetail = (place) => {
  router.push({ name: 'PlaceDetail', params: { id: place.id } })
}

// 分类名称映射
const getCategoryName = (code) => {
  const categoryMap = {
    culture: '文化场馆',
    sightseeing: '观光景点',
    dining: '餐饮美食',
    shopping: '购物娱乐'
  }
  return categoryMap[code] || code
}
</script>

<style scoped>
.place-search {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

.search-controls {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}

.search-box {
  flex: 3;
}

.input-field {
  width: 100%;
  padding: 0.8rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
}

.filter-section {
  display: flex;
  gap: 1rem;
  flex: 1;
}

.filter-select {
  padding: 0.8rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  background: #fff;
}

.results-container {
  margin-top: 2rem;
}

.loading-indicator {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #666;
}

.loader {
  display: inline-block;
  width: 16px;
  height: 16px;
  border: 2px solid #ddd;
  border-radius: 50%;
  border-top-color: #444;
  animation: spin 1s linear infinite;
}

.no-results {
  color: #888;
  text-align: center;
  font-size: 1.2rem;
}

.place-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1.5rem;
}

.place-card {
  cursor: pointer;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.2s, box-shadow 0.2s;
}

.place-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.place-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.place-details {
  padding: 1rem;
}

.place-name {
  margin: 0 0 0.5rem 0;
  font-size: 1.2rem;
  color: #333;
}

.place-address {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 1rem;
}

.rating-section {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.rating-value {
  color: #ffd700;
  font-size: 1.1rem;
}

.rating-count {
  color: #888;
  font-size: 0.9rem;
}

.tags {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.tag {
  background: #f0f0f0;
  padding: 0.3rem 0.8rem;
  border-radius: 12px;
  font-size: 0.8rem;
}
</style>