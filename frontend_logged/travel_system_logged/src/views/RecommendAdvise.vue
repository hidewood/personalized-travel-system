<template>
  <div class="recommend-container" v-loading="isLoading">
    <div class="controls-container">
      <!-- 筛选按钮 -->
      <div class="filter-button-container">
        <el-button type="primary" @click="drawerVisible = true" icon="Filter">筛选</el-button>
      </div>
      <!-- 分类切换器 -->
      <div class="category-selector-container">
        <el-radio-group v-model="selectedCategory" @change="handleCategoryChange">
          <el-radio-button label="attraction">景点</el-radio-button>
          <el-radio-button label="food">美食</el-radio-button>
        </el-radio-group>
      </div>
    </div>

    <el-drawer
      v-model="drawerVisible"
      :title="selectedCategory === 'attraction' ? '景点筛选条件' : '美食筛选条件'"
      direction="ltr"
      :with-header="true"
      size="350px"
      :modal="false"
    >
      <div class="drawer-content">
        <!-- 景点筛选 (条件渲染) -->
        <div v-if="selectedCategory === 'attraction'">
          <div class="filter-section">
            <h4>类型</h4>
            <el-check-tag
              v-for="tag in availableKeywords.attraction.type"
              :key="tag"
              :checked="filterKeywords.attraction.type.includes(tag)"
              @change="toggleKeyword('attraction', 'type', tag)"
              class="keyword-tag"
            >
              {{ tag }}
            </el-check-tag>
          </div>
          <div class="filter-section">
            <h4>价位</h4>
            <el-check-tag
              v-for="tag in availableKeywords.attraction.price"
              :key="tag.label"
              :checked="filterKeywords.attraction.price.includes(tag.value)"
              @change="toggleKeyword('attraction', 'price', tag.value)"
              class="keyword-tag"
            >
              {{ tag.label }}
            </el-check-tag>
          </div>
          <div class="filter-section">
            <h4>距离</h4>
            <el-check-tag
              v-for="tag in availableKeywords.attraction.distance"
              :key="tag.label"
              :checked="filterKeywords.attraction.distance.includes(tag.value)"
              @change="toggleKeyword('attraction', 'distance', tag.value)"
              class="keyword-tag"
            >
              {{ tag.label }}
            </el-check-tag>
          </div>
        </div>

        <!-- 美食筛选 (条件渲染) -->
        <div v-if="selectedCategory === 'food'">
          <div class="filter-section">
            <h4>类型</h4>
            <el-check-tag
              v-for="tag in availableKeywords.food.type"
              :key="tag"
              :checked="filterKeywords.food.type.includes(tag)"
              @change="toggleKeyword('food', 'type', tag)"
              class="keyword-tag"
            >
              {{ tag }}
            </el-check-tag>
          </div>
          <div class="filter-section">
            <h4>价位</h4>
            <el-check-tag
              v-for="tag in availableKeywords.food.price"
              :key="tag.label"
              :checked="filterKeywords.food.price.includes(tag.value)"
              @change="toggleKeyword('food', 'price', tag.value)"
              class="keyword-tag"
            >
              {{ tag.label }}
            </el-check-tag>
          </div>
          <div class="filter-section">
            <h4>距离</h4>
            <el-check-tag
              v-for="tag in availableKeywords.food.distance"
              :key="tag.label"
              :checked="filterKeywords.food.distance.includes(tag.value)"
              @change="toggleKeyword('food', 'distance', tag.value)"
              class="keyword-tag"
            >
              {{ tag.label }}
            </el-check-tag>
          </div>
        </div>
      </div>
      <template #footer>
        <div style="flex: auto">
          <el-button type="primary" @click="handleConfirmFilter">确定</el-button>
          <el-button @click="resetFilters">重置当前分类筛选</el-button>
          <el-button @click="drawerVisible = false">取消</el-button>
        </div>
      </template>
    </el-drawer>

    <div class="results-section">
      <!-- 景点推荐 (条件渲染) -->
      <div class="category-section" v-if="selectedCategory === 'attraction'">
    <!-- <h3 v-if="!isLoading && filteredAttractions.length > 0">推荐景点</h3> -->
    <div v-if="!isLoading && filteredAttractions.length > 0" class="place-grid">
      <div
        v-for="item in filteredAttractions"
        :key="'attr-' + item.location_id"
        class="place-card"
        @click="viewDetail(item.location_id)"
      >
        <img :src="item.Img" alt="场所图片" class="place-image" />
        <div class="place-details">
          <h3 class="place-name">{{ item.name }}</h3>
          <p class="place-address">{{ item.address }}</p>
          <div class="rating-section">
            <span class="rating-value">⭐ {{ item.rating ?? item.evaluation }}</span>
            <span class="rating-count">({{ item.reviews ?? item.popularity }})</span>
          </div>
          <div class="tags">
            <span
              v-for="(tag, index) in item.tags || (item.keyword ? item.keyword.split(',') : [])"
              :key="index"
              class="tag"
            >
              {{ tag }}
            </span>
          </div>
        </div>
      </div>
    </div>
    <el-empty v-if="!isLoading && filteredAttractions.length === 0 && allAttractions.length > 0" description="当前筛选条件下没有找到合适的景点"></el-empty>
    <el-empty v-if="!isLoading && allAttractions.length === 0" description="暂无景点推荐"></el-empty>
  </div>

       <!-- 美食推荐 (条件渲染) -->
      <div class="category-section" v-if="selectedCategory === 'food'">
        <h3 v-if="!isLoading && filteredFood.length > 0">推荐美食</h3>
        <el-row :gutter="20">
          <el-col :span="8" v-for="item in filteredFood" :key="'food-' + item.location_id" class="result-col">
             <el-card class="result-card">
              <template #header>
                <div class="card-header">
                  <span>{{ item.name }}</span>
                </div>
              </template>
              <div>
                <p>类型: {{ item.keyword }}</p>
                <p>热度: {{ item.popularity }} | 评分: {{ item.evaluation }}</p>
                 <p v-if="item.price !== null && item.price !== undefined">价格: {{ formatPrice(item.price) }}</p>
                 <!-- 可以添加距离显示，如果计算了的话 -->
                 <!-- <p v-if="item.calculatedDistance !== undefined">距离: {{ item.calculatedDistance }} 米</p> -->
              </div>
              <template #footer>
                <el-button type="text" @click="viewDetail(item.location_id)">查看详情</el-button>
              </template>
            </el-card>
          </el-col>
        </el-row>
         <el-empty v-if="!isLoading && filteredFood.length === 0 && allFood.length > 0" description="当前筛选条件下没有找到合适的美食"></el-empty>
         <el-empty v-if="!isLoading && allFood.length === 0" description="暂无美食推荐"></el-empty>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue';
// --- 修改: 引入 Radio 相关组件 ---
import { ElButton, ElDrawer, ElCheckTag, ElCard, ElEmpty, ElRow, ElCol, ElMessage, vLoading,  ElRadioGroup, ElRadioButton } from 'element-plus';
// --- 修改结束 ---
//import { getPopularRecommendations } from '@/api/recommend';

import forbiddenCityImg from '@/assets/forbidden_city.jpg';


const allAttractions = ref([
  {
    location_id: 1,
    name: '故宫博物院',
    address: '北京市东城区景山前街4号',
    rating: 4.8,
    popularity: 1250,
    keyword: '历史,免费,室内',
    Img: forbiddenCityImg
  }
]);
const filteredAttractions = ref([...allAttractions.value]);
const fetchInitialRecommendations = async () => {
  isLoading.value = true;
  allAttractions.value = [{
    location_id: 1,
    name: '故宫博物院',
    address: '北京市东城区景山前街4号',
    rating: 4.8,
    popularity: 1250,
    keyword: '历史,免费,室内',
    Img: forbiddenCityImg
  }];
  filteredAttractions.value = [...allAttractions.value];
  isLoading.value = false;
}
// const router = useRouter(); // 如果 viewDetail 需要跳转，取消注释
const isLoading = ref(false);
const drawerVisible = ref(false);

// 分离存储推荐结果
//const allAttractions = ref([]); // API获取的原始景点数据
//const filteredAttractions = ref([]); // 筛选后用于显示的景点数据
const allFood = ref([]); // API获取的原始美食数据
const filteredFood = ref([]); // 筛选后用于显示的美食数据
const selectedCategory = ref('attraction');
// 可用的筛选关键词
const availableKeywords = ref({
  attraction: {
    type: ['文化', '历史', '公园', '博物馆', '登山', '海滨', '湖泊', '古迹', '自然风光', '主题公园'],
    price: [ // value 可以是范围字符串或特定值，用于匹配 item.price
      { label: '免费', value: '0' },
      { label: '50元以下', value: '1-49' },
      { label: '50-100元', value: '50-100' },
      { label: '100元以上', value: '101+' }
    ],
    distance:[
        { label: "500米以内", value: 500 },
        { label: "1000米以内", value: 1000 },
        { label: "2000米以内", value: 2000 },
        { label: "3000米以内", value: 3000 }
    ]
  },
  food: {
    type: ['地方小吃', '特色菜', '火锅', '甜点', '海鲜', '素食', '烧烤', '饮品'],
     price: [ // 美食的价格范围可能不同
      { label: '20元以下', value: '1-19' },
      { label: '20-50元', value: '20-50' },
      { label: '50-100元', value: '51-100' },
      { label: '100元以上', value: '101+' }
    ],
    distance:[
        { label: "500米以内", value: 500 },
        { label: "1000米以内", value: 1000 },
        { label: "2000米以内", value: 2000 },
        { label: "3000米以内", value: 3000 }
    ]
  }
});

// 用户选择的筛选关键词 (使用 reactive)
const filterKeywords = reactive({
  attraction: { type: [], price: [],distance:[] },
  food: { type: [], price: [] ,distance:[]}
});

// const userInfo = ref(null); // 如果不需要混合推荐，可以注释掉

// // 获取当前用户信息 (如果不需要混合推荐，可以注释掉)
// const fetchUserInfo = async () => { ... };

// 获取初始推荐 (分别获取景点和美食)
// const fetchInitialRecommendations = async () => {
//   isLoading.value = true;
//   try {
//     // 并行获取景点和美食
//     const [attrRes, foodRes] = await Promise.all([
//       getPopularRecommendations({ type: 'attraction', limit: 50 }),
//       getPopularRecommendations({ type: 'food', limit: 50 })
//     ]);

//     // 处理景点数据
//     if (attrRes.code === 0 && attrRes.data?.recommendations) {
//       allAttractions.value = attrRes.data.recommendations;
//       filteredAttractions.value = applyFrontendFilter(allAttractions.value, 'attraction');
//     } else {
//       allAttractions.value = [];
//       filteredAttractions.value = [];
//       console.warn('获取景点推荐列表失败:', attrRes.message || '未知错误');
//     }

//     // 处理美食数据
//     if (foodRes.code === 0 && foodRes.data?.recommendations) {
//       allFood.value = foodRes.data.recommendations;
//       filteredFood.value = applyFrontendFilter(allFood.value, 'food');
//     } else {
//       allFood.value = [];
//       filteredFood.value = [];
//        console.warn('获取美食推荐列表失败:', foodRes.message || '未知错误');
//     }

//      if (filteredAttractions.value.length === 0 && filteredFood.value.length === 0 && allAttractions.value.length === 0 && allFood.value.length === 0) {
//          ElMessage.warning('未能获取到任何推荐信息');
//      }

//   } catch (error) {
//     console.error("获取推荐失败:", error);
//     ElMessage.error('加载推荐数据时出错');
//     allAttractions.value = [];
//     filteredAttractions.value = [];
//     allFood.value = [];
//     filteredFood.value = [];
//   } finally {
//     isLoading.value = false;
//   }
// };

// 前端筛选逻辑 (增加 category 参数)
const applyFrontendFilter = (dataToFilter, category) => {
  const selectedTypes = filterKeywords[category].type;
  const selectedPrices = filterKeywords[category].price; // price value 是 '0', '1-49', '50-100', '101+'
  const selectedDistances = filterKeywords[category].distance;
  if (selectedTypes.length === 0 && selectedPrices.length === 0) {
    return dataToFilter; // 没有筛选条件，返回全部
  }
  const userLocation = null; // 需要获取用户位置 { latitude: number, longitude: number }
  return dataToFilter.filter(item => {
    // 类型筛选
    let typeMatch = true;
    if (selectedTypes.length > 0) {
      const itemKeywords = item.keyword ? item.keyword.split(',').map(k => k.trim()) : [];
      typeMatch = selectedTypes.some(selectedType => itemKeywords.includes(selectedType));
    }

    // 价位筛选
    let priceMatch = true;
    if (selectedPrices.length > 0) {
        const itemPrice = parseFloat(item.price); // 确保价格是数字
        if (isNaN(itemPrice)) { // 如果价格无效或不存在
            priceMatch = selectedPrices.includes('0'); // 假设无价格视为免费？或者直接不匹配？这里假设不匹配除非选了免费
        } else {
            priceMatch = selectedPrices.some(range => {
                if (range === '0') return itemPrice === 0;
                if (range === '101+') return itemPrice >= 101;
                const [min, max] = range.split('-').map(parseFloat);
                return itemPrice >= min && itemPrice <= max;
            });
        }
    }
    let distanceMatch = true;
    if (selectedDistances.length > 0 && userLocation) { // 只有在选择了距离且获取到用户位置时才筛选
        // 假设 item 有 latitude 和 longitude 属性
        // const itemDistance = calculateDistance(userLocation, { latitude: item.latitude, longitude: item.longitude }); // 你需要实现 calculateDistance 函数
        const itemDistance = item.distance; // 假设后端直接返回了距离或你有此属性

        if (itemDistance === null || itemDistance === undefined) {
            distanceMatch = false; // 没有距离信息则不匹配
        } else {
            // 检查是否满足 *任何一个* 选中的距离上限
            // 注意：这里假设用户选择多个距离是 OR 关系 (例如 "500米以内" 或 "1000米以内")
            // 如果是 AND 关系 (几乎不可能)，逻辑需要修改
             // 找到用户选择的最大距离限制
             const maxSelectedDistance = Math.max(...selectedDistances);
             distanceMatch = itemDistance <= maxSelectedDistance;

            // 如果希望严格匹配每个选中的范围 (例如只选了500m，则100m的匹配，600m的不匹配)
            // distanceMatch = selectedDistances.some(maxDist => itemDistance <= maxDist);
        }
    } else if (selectedDistances.length > 0 && !userLocation) {
        // 如果选了距离但没有用户位置，可以暂时认为都不匹配，或给出提示
        // distanceMatch = false;
        // console.warn("已选择距离筛选，但无法获取用户位置");
    }

    return typeMatch && priceMatch&& distanceMatch;
  });
};


// 切换关键词选中状态 (增加 category 和 subCategory 参数)
const toggleKeyword = (category, subCategory, keyword) => {
  const selectedList = filterKeywords[category][subCategory];
  const index = selectedList.indexOf(keyword);
  if (subCategory === 'distance') {
      // 单选逻辑：如果点击的是未选中的，则清空当前选择并加入新的；如果点击的是已选中的，则取消选择
      if (index === -1) {
          selectedList.length = 0; // 清空数组
          selectedList.push(keyword);
      } else {
          selectedList.splice(index, 1); // 取消选择
      }
  } else { // type 和 price 保持多选逻辑
      if (index === -1) {
        selectedList.push(keyword);
      } else {
        selectedList.splice(index, 1);
      }
  }
};

// 处理筛选确认 (现在只处理当前分类)
const handleConfirmFilter = () => {
  isLoading.value = true;
  const category = selectedCategory.value; // 获取当前分类

  if (category === 'attraction') {
    filteredAttractions.value = applyFrontendFilter(allAttractions.value, 'attraction');
  } else if (category === 'food') {
    filteredFood.value = applyFrontendFilter(allFood.value, 'food');
  }

  setTimeout(() => {
      isLoading.value = false;
      // 更新提示信息逻辑 (可选，可以更精确)
      const currentFilteredList = category === 'attraction' ? filteredAttractions.value : filteredFood.value;
      const currentAllList = category === 'attraction' ? allAttractions.value : allFood.value;
      const currentFilters = filterKeywords[category];
      const hasActiveFilters = currentFilters.type.length > 0 || currentFilters.price.length > 0 || currentFilters.distance.length > 0;

      if (currentFilteredList.length === 0 && currentAllList.length > 0 && hasActiveFilters) {
           ElMessage.info(`当前筛选条件下没有找到合适的${category === 'attraction' ? '景点' : '美食'}`);
      } else if (currentFilteredList.length === 0 && currentAllList.length === 0) {
           ElMessage.info(`暂无${category === 'attraction' ? '景点' : '美食'}推荐`);
      }
  }, 300);
  // 不关闭侧边栏
};

// 重置筛选条件 (只重置当前分类)
const resetFilters = () => {
    const category = selectedCategory.value;
    filterKeywords[category].type = [];
    filterKeywords[category].price = [];
    filterKeywords[category].distance = [];
    // 重置后立即应用筛选，显示当前分类的所有内容
    handleConfirmFilter();
};

// --- 新增: 处理分类切换 ---
const handleCategoryChange = (newCategory) => {
  console.log('Category changed to:', newCategory);
  // 切换分类时，筛选结果会根据 v-if 自动切换显示
  // 你可以选择是否在切换时重置筛选条件或保留之前的筛选状态
  // 这里暂时不重置，保留筛选状态
  // 如果需要重置，可以调用 resetFilters()
};
// --- 新增结束 ---


// 格式化价格显示
const formatPrice = (price) => {
    const numPrice = parseFloat(price);
    if (isNaN(numPrice) || numPrice === 0) return '免费';
    return `¥${numPrice.toFixed(2)}`; // 保留两位小数
}

// 查看详情
const viewDetail = (locationId) => {
  console.log("跳转到详情页，ID:", locationId);
  ElMessage.info(`跳转到地点 ${locationId} 的详情页 (功能待实现)`);
  // router.push(`/location/${locationId}`); // 示例路由
};

// 组件挂载时执行
onMounted(async () => {
  // await fetchUserInfo(); // 如果需要混合推荐，取消注释
  fetchInitialRecommendations(); // 获取初始数据
})

</script>

<style scoped> 
.recommend-container {
  padding: 20px;
  max-width: 1200px;
  margin: 20px auto;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0,0,0,0.1);
  position: relative;
}

.filter-button-container {
  margin-bottom: 20px;
  text-align: left;
}

.drawer-content {
  padding: 0 20px;
  height: calc(100% - 60px); /* 减去可能的 header/footer 高度 */
  overflow-y: auto; /* 内容多时可滚动 */
}

.filter-section {
  margin-bottom: 20px; /* 减小一点间距 */
}

.filter-section h4 {
  margin-top: 0;
  margin-bottom: 10px;
  font-size: 14px; /* 稍小一点 */
  color: #606266;
  /* border-bottom: 1px solid #eee; */
  padding-bottom: 5px;
}

.keyword-tag {
  margin-right: 8px;
  margin-bottom: 8px;
  cursor: pointer;
}

.results-section {
  margin-top: 20px;
}

.category-section {
    margin-bottom: 30px; /* 分类之间的间距 */
}

.category-section h3 {
    margin-bottom: 20px;
    font-size: 18px;
    color: #303133;
    text-align: center;
    font-weight: 600;
}

.result-col {
    margin-bottom: 20px;
}

.result-card {
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
}

.result-card p {
  font-size: 13px;
  color: #666;
  margin-bottom: 5px;
  line-height: 1.4;
}

.el-card__footer {
    padding: 10px 20px;
    border-top: 1px solid #ebeef5;
    text-align: right;
}

/* 微调 Drawer Footer */
.el-drawer__footer {
    padding: 10px 20px;
    border-top: 1px solid #ebeef5;
    box-shadow: 0 -2px 12px 0 rgba(0,0,0,0.05); /* 给页脚加点阴影 */
}

/* 分隔线样式 */
.el-divider--horizontal {
    margin: 30px 0;
}
.el-divider__text {
    font-size: 16px;
    font-weight: 500;
    color: #303133;
}

.controls-container {
  display: flex;
  justify-content: space-between; /* 让按钮和切换器分布在两端 */
  align-items: center; /* 垂直居中对齐 */
  margin-bottom: 20px;
}

.filter-button-container {
  /* 筛选按钮保持在左侧 */
}

.category-selector-container {
 /* 分类切换器靠右 */
}

/* --- 修改: 为选中状态的样式添加 !important --- */
.category-selector-container .el-radio-button__original-radio:checked + .el-radio-button__inner {
  /* 使用 Element Plus 的 CSS 变量来保持风格一致 */
  background-color: var(--el-color-primary) !important;
  border-color: var(--el-color-primary) !important;
  color: var(--el-color-white) !important;
  /* box-shadow 可能也需要调整，具体取决于 Element Plus 版本和主题 */
   box-shadow: -1px 0 0 0 var(--el-color-primary-light-3) !important; /* 示例，可能需要微调 */
}
/* --- 修改结束 --- */

/* 可选: 鼠标悬浮在非选中按钮上时的样式 */
.category-selector-container .el-radio-button:not(.is-active) .el-radio-button__inner:hover {
   color: var(--el-color-primary);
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