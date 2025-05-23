<template>
  <div class="search-page">
      <div class="search-container">
    <div class="search-form">
      <!-- 起始地点和查询方式并排 -->
      <div class="form-row dual-column">
        <div class="form-item compact">
          <label class="form-label">起始地点</label>
          <el-select
            v-model="startLocation"
            filterable
            remote
            placeholder="请输入或选择起始位置"
            class="elegant-select"
            :remote-method="mockRemoteMethod"
          >
            <el-option
              v-for="item in mockLocations"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </div>

        <div class="form-item compact">
          <label class="form-label">查询方式</label>
          <el-radio-group v-model="searchMode" class="modern-radio-group">
            <el-radio-button label="type">类型查询</el-radio-button>
            <el-radio-button label="name">名称查询</el-radio-button>
          </el-radio-group>
        </div>
      </div>

      <!-- 动态查询输入区域 -->
      <div class="form-row">
        <div class="form-item full-width">
          <div v-if="searchMode === 'name'">
            <label class="form-label">场所名称</label>
            <el-input
              v-model="nameQuery"
              placeholder="输入场所名称（支持模糊匹配）"
              class="modern-input"
              clearable
            >
              <template #prefix>
                <el-icon><Search /></el-icon>
              </template>
            </el-input>
          </div>

          <div v-if="searchMode === 'type'">
            <label class="form-label">场所类型</label>
            <el-select
              v-model="type"
              placeholder="选择场所类型"
              class="modern-select"
              clearable @change="nameQuery = ''"
            >
              <el-option label="全部场所" :value="null" />
              <el-option label="教育类" :value="0" />
              <el-option label="文化类" :value="1" />
              <el-option label="自然类" :value="2" />
              <el-option label="娱乐类" :value="3" />
              <el-option label="交通类" :value="4" />
            </el-select>
          </div>
        </div>
      </div>

      <!-- 距离选择 -->
      <div class="form-row">
        <div class="form-item full-width">
          <label class="form-label">搜索范围</label>
          <div class="slider-container">
            <el-slider
              v-model="distance"
              :min="500"
              :max="5000"
              :step="500"
              show-stops
              class="modern-slider"
            />
            <div class="distance-display">{{ distance }}米</div>
          </div>
        </div>
      </div>

      <!-- 搜索按钮 -->
      <div class="form-row">
        <el-button
          type="primary"
          class="search-btn"
          @click="searchPlaces"
          :loading="loading"
        >
          <el-icon class="btn-icon"><Search /></el-icon>
          <span>立即搜索</span>
        </el-button>
      </div>
    </div>
  </div>

    <!-- 查询结果 -->
    <div v-if="showResults" class="results-section">
      <div class="result-count">找到 {{ places.length }} 个场所</div>
      
      <div class="place-grid">
        <div 
          v-for="place in places"
          :key="place.vertex_id"
          class="place-card"
        >
         <div class="card-header">
      <h3 class="place-title">
        <el-icon class="pin-icon"><Location /></el-icon>
        {{ place.name }}
      </h3>
      <div class="type-tag" :style="typeTagStyle(place.type)">
        {{ getTypeName(place.type) }}
      </div>
    </div>

    <div class="card-content">
      <div class="metric-group">
        <div class="metric-item">
          <el-icon class="metric-icon"><Position /></el-icon>
          <div class="metric-value">
            <span class="number">{{ Math.round(place.distance) }}</span>
            <span class="unit">米</span>
            <span v-if="place.distance > distance" class="exceed-tag">超出范围</span>
          </div>
        </div>
        <div class="metric-item">
          <el-icon class="metric-icon"><Clock /></el-icon>
          <div class="metric-value">
            步行约<span class="number">{{ Math.round(place.distance/80) }}</span>分钟
          </div>
        </div>
      </div>

      <div class="action-buttons">
        <button 
          class="map-btn"
          @click="viewOnMap(place)"
        >
          <div class="btn-gradient"></div>
          <el-icon class="btn-icon"><MapLocation /></el-icon>
          <span class="btn-text">查看地图</span>
        </button>
        
        <button 
          class="route-btn"
          @click="planRoute(place)"
        >
          <div class="btn-gradient"></div>
          <el-icon class="btn-icon"><Promotion /></el-icon>
          <span class="btn-text">路线规划</span>
        </button>
      </div>
    </div>

    <div class="card-footer-line" :style="typeLineStyle(place.type)"></div>
        </div>
      </div>

      <!-- 无结果提示 -->
      <el-empty v-if="places.length === 0" description=" ">
        <template #description>
          <div class="empty-tips">
            <p>未找到符合条件的场所</p>
            <p v-if="searchMode === 'name'" class="search-tips">
              提示：尝试缩短关键词或检查拼写
            </p>
          </div>
        </template>
      </el-empty>
    </div>
    </div>
</template>

<script>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'
//import axios from 'axios'
import { ElMessage } from 'element-plus'
export default {
  name: 'PlaceSearch',    
  setup() {
    const router = useRouter()
     const startLocation = ref('')
    const mockLocations = ref([
      { value: '1', label: '北京邮电大学西门' },
      { value: '2', label: '中关村地铁站' },
      { value: '3', label: '五道口购物中心' }
    ])
    const mockRemoteMethod = (query) => {
      console.log('搜索地点:', query)
    }
    const typeLineStyle = (type) => {
  const lineColors = {
    0: '#1976d2',
    1: '#827717', 
    2: '#2e7d32',
    3: '#c62828',
    4: '#6a1b9a'
  }
  return { backgroundColor: lineColors[type] || '#666' }
}
const typeTagStyle = (type) => {
  const typeColors = {
    0: { background: '#e3f2fd', color: '#1976d2' },
    1: { background: '#f0f4c3', color: '#827717' },
    2: { background: '#c8e6c9', color: '#2e7d32' },
    3: { background: '#ffcdd2', color: '#c62828' },
    4: { background: '#e1bee7', color: '#6a1b9a' }
  }
  return typeColors[type] || { background: '#f5f5f5', color: '#666' }
} 
    const searchMode = ref('type') // 默认使用类型查询
    const nameQuery = ref('') // 名称查询字段
    const type = ref(null)
    const distance = ref(1000)
    const defaultCoords = {
      x: 116.3588, // 默认经度（北京邮电大学）
      y: 39.9615   // 默认纬度（北京邮电大学）
    }
    watch(searchMode, (newMode) => {
      if (newMode === 'type') {
        nameQuery.value = ''; // 清空名称
      } else if (newMode === 'name') {
        type.value = null; // 清空类型
      }
    })

    // 查询状态
    const loading = ref(false)
    const places = ref([])
    const showResults = ref(false)

    // 查询场所
    const searchPlaces = async () => {
      // 验证查询条件
      if (searchMode.value === 'name' && !nameQuery.value.trim()) {
        ElMessage.warning('请输入场所名称')
        return
      }

      if (searchMode.value === 'type' && type.value === null) {
        ElMessage.warning('请选择场所类型')
        return
      }

      loading.value = true
      showResults.value = false
      places.value = []

      try {
        // 使用合理的查询半径
        const searchDistance = distance.value // 使用用户设置的距离

        // 使用数据库中的坐标范围，尝试多个不同的坐标点
        // 这样可以覆盖更大的区域，提高查找成功率
        const searchCoords = [
          { x: 150, y: 400 },  // 原始坐标
          { x: 200, y: 400 },  // 向右偏移
          { x: 150, y: 450 },  // 向上偏移
          { x: 100, y: 400 },  // 向左偏移
          { x: 150, y: 350 }   // 向下偏移
        ]

        // 使用第一个坐标点进行查询
        let x = searchCoords[0].x
        let y = searchCoords[0].y

        // 构建URL，包含基本参数
        let url = `http://localhost:5000/api/path/spots?x=${x}&y=${y}&distance=${searchDistance}`

        // 根据查询模式添加不同的参数
        if (searchMode.value === 'type' && type.value !== null) {
          url += `&type=${type.value}`
        } else if (searchMode.value === 'name' && nameQuery.value.trim()) {
          // 确保名称参数正确编码
          const encodedName = encodeURIComponent(nameQuery.value.trim())
          url += `&name=${encodedName}`
          console.log('查询名称:', nameQuery.value.trim())
          console.log('编码后的名称参数:', encodedName)
        }

        console.log('API请求URL:', url)
        console.log('查询参数:', {
          坐标: `(${x}, ${y})`,
          距离: searchDistance,
          名称: nameQuery.value.trim(),
          类型: type.value
        })

        const response = await fetch(url)
        console.log('响应状态:', response.status, response.statusText)

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`)
        }

        const data = await response.json()
        console.log('API响应数据:', data)

        // 如果是按名称查询且没有找到结果，使用专门的名称查询API
        if (data.length === 0 && searchMode.value === 'name') {
          console.log('常规查询未找到结果，尝试使用专门的名称查询API...')

          // 使用专门的名称查询API，传递坐标以便计算距离
          const nameSearchUrl = `http://localhost:5000/api/path/search-by-name?name=${encodeURIComponent(nameQuery.value.trim())}&x=${x}&y=${y}`

          console.log('名称查询API请求URL:', nameSearchUrl)

          try {
            const nameSearchResponse = await fetch(nameSearchUrl)
            if (nameSearchResponse.ok) {
              const nameSearchData = await nameSearchResponse.json()
              console.log('名称查询API响应数据:', nameSearchData)

              if (nameSearchData.length > 0) {
                console.log(`名称查询API找到 ${nameSearchData.length} 个匹配场所`)
                data.push(...nameSearchData)
              } else {
                console.log('名称查询API未找到匹配场所')

                // 如果专门的API也没找到，尝试获取所有顶点进行匹配
                console.log('尝试获取所有顶点进行匹配...')
                const allVerticesResponse = await fetch(`http://localhost:5000/api/path/all-vertices?limit=1000`)
                const allVerticesData = await allVerticesResponse.json()

                console.log(`数据库中共有 ${allVerticesData.total} 个顶点`)

                // 检查是否有匹配的名称
                const searchName = nameQuery.value.trim().toLowerCase()
                // 打印所有顶点的名称，用于调试
                console.log("所有顶点:", allVerticesData.vertices.map(v => v.name))

                // 查找所有包含查询词的顶点
                const matchingVertices = allVerticesData.vertices.filter(v => {
                  if (!v.name) return false;
                  const lowerName = v.name.toLowerCase();
                  const isMatch = lowerName.includes(searchName);
                  if (isMatch) {
                    console.log(`匹配顶点: ${v.name} (ID: ${v.vertex_id}, 类型: ${v.type})`);
                  }
                  return isMatch;
                })

                if (matchingVertices.length > 0) {
                  console.log('找到匹配的顶点:', matchingVertices)

                  // 将匹配的顶点转换为场所格式，并计算距离
                  const matchingSpots = matchingVertices.map(v => {
                    // 计算与当前位置的欧几里得距离
                    const dx = v.x - x;
                    const dy = v.y - y;
                    const distance = Math.round(Math.sqrt(dx * dx + dy * dy));

                    return {
                      vertex_id: v.vertex_id,
                      name: v.name,
                      x: v.x,
                      y: v.y,
                      type: v.type,
                      distance: distance // 计算实际距离
                    };
                  })

                  data.push(...matchingSpots)
                } else {
                  console.log('数据库中没有名称匹配的顶点')
                }
              }
            }
          } catch (error) {
            console.error('名称查询API请求失败:', error)
          }
        }

        // 检查是否有重复的场所（相同的vertex_id）
        const uniqueData = [];
        const seenIds = new Set();

        for (const place of data) {
          if (!seenIds.has(place.vertex_id)) {
            seenIds.add(place.vertex_id);
            uniqueData.push(place);
          }
        }

        console.log(`去重前有 ${data.length} 个场所，去重后有 ${uniqueData.length} 个场所`);

        // 按距离排序
        uniqueData.sort((a, b) => a.distance - b.distance);

        // 如果是按名称查询，先显示所有匹配的结果，不考虑距离限制
        if (searchMode.value === 'name') {
          // 先显示所有匹配的结果
          places.value = uniqueData;
          showResults.value = true;

          // 提示用户有多少结果在距离范围内
          const inRangeCount = uniqueData.filter(place => place.distance <= distance.value).length;

          if (uniqueData.length > 0) {
            if (inRangeCount === uniqueData.length) {
              ElMessage.success(`找到 ${uniqueData.length} 个场所，全部在 ${distance.value} 米范围内`);
            } else {
              ElMessage.success(`找到 ${uniqueData.length} 个场所，其中 ${inRangeCount} 个在 ${distance.value} 米范围内`);
            }
          } else {
            ElMessage.info('未找到符合条件的场所');
          }
        } else {
          // 按类型查询时，过滤掉超出用户设定距离的结果
          const filteredData = uniqueData.filter(place => place.distance <= distance.value);

          places.value = filteredData;
          showResults.value = true;

          if (places.value.length === 0) {
            if (uniqueData.length > 0) {
              // 有结果但都超出了距离范围
              ElMessage.info(`找到 ${uniqueData.length} 个场所，但都超出了设定的 ${distance.value} 米范围`);
            } else {
              ElMessage.info('未找到符合条件的场所');
            }
          } else {
            ElMessage.success(`找到 ${places.value.length} 个场所，按距离排序`);
          }
        }
      } catch (error) {
        console.error('查询场所失败:', error)
        ElMessage.error('查询场所失败: ' + error.message)
      } finally {
        loading.value = false
      }
    }

    // 获取场所类型名称
    const getTypeName = (type) => {
      switch (type) {
        case 0: return '教育类'
        case 1: return '文化类'
        case 2: return '自然类'
        case 3: return '娱乐类'
        case 4: return '交通类'
        default: return '未知类型'
      }
    }

    // 在地图上查看场所
    const viewOnMap = (place) => {
      router.push({
        path: '/route', // 修正路径，与路由配置匹配
        query: {
          lng: place.x / 10000, // 转换回浮点数
          lat: place.y / 10000, // 转换回浮点数
          name: place.name
        }
      })
    }

    // 规划路线
    const planRoute = (place) => {
      router.push({
        path: '/route', // 修正路径，与路由配置匹配
        query: {
          startLng: defaultCoords.x,
          startLat: defaultCoords.y,
          endLng: place.x / 10000, // 转换回浮点数
          endLat: place.y / 10000, // 转换回浮点数
          endName: place.name
        }
      })
    }

    return {
      startLocation,
      mockLocations,
      mockRemoteMethod,
      typeTagStyle,
      searchMode,
      nameQuery,
      type,
      distance,
      loading,
      places,
      showResults,
      searchPlaces,
      getTypeName,
      viewOnMap,
      planRoute,
      typeLineStyle
    }
  }
}
</script>

<style scoped> 
.search-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  background-color: #f8f9fa;
}





.search-container {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.06);
  padding: 2rem;
  margin: 2rem auto;
  max-width: 800px;
}

.form-row {
  margin-bottom: 1.5rem;
  &.dual-column {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }
}

.form-label {
  display: block;
  margin-bottom: 0.75rem;
  font-weight: 500;
  color: #2d3436;
  font-size: 0.9rem;
}

/* 现代输入样式 */
:deep(.elegant-select) {
  --el-select-input-focus-border-color: #6c5ce7;
  --el-select-border-color-hover: #a8a4f0;

  .el-input__wrapper {
    border-radius: 10px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
    transition: all 0.3s ease;

    &:hover {
      box-shadow: 0 4px 8px rgba(108, 92, 231, 0.1);
    }

    &.is-focus {
      box-shadow: 0 0 0 3px rgba(108, 92, 231, 0.2);
    }
  }
}

/* 现代单选按钮组 */
.modern-radio-group {
  :deep(.el-radio-button) {
    --el-radio-button-checked-bg-color: #6c5ce7;
    --el-radio-button-checked-text-color: white;

    .el-radio-button__inner {
      border-radius: 8px !important;
      padding: 0.7rem 1.2rem;
      transition: all 0.2s ease;
      border: 2px solid #e0e0e0;

      &:hover {
        transform: translateY(-1px);
        box-shadow: 0 3px 6px rgba(0, 0, 0, 0.08);
      }
    }
  }
}

/* 统一输入控件 */
.modern-input, .modern-select {
  :deep(.el-input__wrapper) {
    background: #f8f9fa;
    border-radius: 10px;
    padding: 0.8rem 1rem;
    border: 2px solid #e9ecef;
    transition: all 0.3s ease;

    &:hover {
      border-color: #d4d4f0;
      background: white;
    }

    &.is-focus {
      border-color: #6c5ce7;
      box-shadow: 0 0 0 3px rgba(108, 92, 231, 0.15);
    }
  }
}

/* 现代滑块样式 */
.modern-slider {
  :deep(.el-slider__runway) {
    height: 6px;
    background: #f1f3f5;
    border-radius: 3px;

    .el-slider__bar {
      background: linear-gradient(90deg, #6c5ce7, #857ceb);
      height: 6px;
    }

    .el-slider__button {
      width: 18px;
      height: 18px;
      border: 3px solid #6c5ce7;
      background: white;
      box-shadow: 0 2px 6px rgba(108, 92, 231, 0.3);
    }
  }
}

.slider-container {
  position: relative;
  padding-top: 1.5rem;

  .distance-display {
    position: absolute;
    top: -5px;
    right: 0;
    background: #6c5ce7;
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.85rem;
    box-shadow: 0 2px 6px rgba(108, 92, 231, 0.3);
  }
}

/* 搜索按钮 */
.search-btn {
  width: 100%;
  padding: 1rem;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 500;
  letter-spacing: 0.5px;
  background: linear-gradient(135deg, #6c5ce7, #857ceb);
  border: none;
  transition: all 0.3s ease;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 12px rgba(108, 92, 231, 0.3);
  }

  .btn-icon {
    margin-right: 0.8rem;
    font-size: 1.1rem;
  }
}












 
.form-item {
  margin-bottom: 20px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: #2d3436;
  font-weight: 600;
}

/* 自定义下拉框样式 */
.custom-select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.custom-select:focus {
  border-color: #6c5ce7;
  outline: none;
  box-shadow: 0 0 0 3px rgba(108,92,231,0.1);
}

/* 场所卡片布局 */
.place-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
  padding: 15px 0;
}
.place-card {
  background: #ffffff;
  border-radius: 18px;
  padding: 20px;
  position: relative;
  overflow: hidden;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(0, 0, 0, 0.06);
}

.place-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.12);
}

/* 头部区域 */
.card-header {
  display: flex;
  align-items: center;
  margin-bottom: 18px;
  position: relative;
}

.pin-icon {
  color: #ff6b6b;
  font-size: 20px;
  margin-right: 8px;
}

.place-title {
  font-size: 18px;
  font-weight: 600;
  color: #2d3436;
  margin: 0;
  flex: 1;
  letter-spacing: 0.5px;
}

/* 类型标签 */
.type-tag {
  font-size: 12px;
  padding: 6px 14px;
  border-radius: 20px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
}

/* 数据指标 */
.metric-group {
  background: linear-gradient(135deg, #f8f9fa 0%, #f1f3f5 100%);
  border-radius: 14px;
  padding: 16px;
  margin: 16px 0;
}

.metric-item {
  display: flex;
  align-items: center;
  margin-bottom: 12px;
}

.metric-item:last-child {
  margin-bottom: 0;
}

.metric-icon {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(108, 92, 231, 0.1);
  border-radius: 8px;
  color: #6c5ce7;
  margin-right: 12px;
}

.metric-value {
  font-size: 14px;
  color: #636e72;
}

.number {
  font-weight: 600;
  color: #2d3436;
  margin: 0 4px;
}

.unit {
  font-size: 0.9em;
}

.exceed-tag {
  background: #fff3cd;
  color: #856404;
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 10px;
  margin-left: 8px;
}

/* 按钮深度优化 */
.action-buttons {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.map-btn, .route-btn {
  position: relative;
  height: 48px;
  border: none;
  border-radius: 12px;
  overflow: hidden;
  background: white;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
}

.map-btn {
  color: #1976d2;
}

.route-btn {
  color: #2e7d32;
}

.btn-gradient {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  opacity: 0.1;
  transition: opacity 0.3s ease;
}

.map-btn .btn-gradient {
  background: linear-gradient(135deg, #1976d2 0%, #64b5f6 100%);
}

.route-btn .btn-gradient {
  background: linear-gradient(135deg, #2e7d32 0%, #81c784 100%);
}

.btn-icon {
  font-size: 18px;
  margin-right: 8px;
  position: relative;
  z-index: 1;
}

.btn-text {
  font-weight: 500;
  position: relative;
  z-index: 1;
}

/* 悬停效果 */
.map-btn:hover, .route-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
}

.map-btn:hover .btn-gradient {
  opacity: 0.15;
}

.route-btn:hover .btn-gradient {
  opacity: 0.15;
}

/* 底部装饰线 */
.card-footer-line {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: currentColor;
  opacity: 0.2;
}
@media (max-width: 768px) {
  .form-row.dual-column {
    grid-template-columns: 1fr;
  }

  .search-container {
    padding: 1.5rem;
    margin: 1rem;
  }

  .form-label {
    font-size: 0.85rem;
  }
}
/* 响应式优化 */
/* @media (max-width: 768px) {
  .place-card {
    padding: 16px;
  }
  
  .action-buttons {
    grid-template-columns: 1fr;
  }
  
  .map-btn, .route-btn {
    height: 44px;
  }
} */
</style>




