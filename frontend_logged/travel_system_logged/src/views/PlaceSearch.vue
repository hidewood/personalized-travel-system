<template>
  <div class="search-page">

    <div class="search-container">
      <div class="search-form">
        <div class="form-item">
          <label>搜索方式</label>
          <el-radio-group v-model="searchMode" class="search-mode-group">
            <el-radio :label="'type'">按类型搜索</el-radio>
            <el-radio :label="'name'">按名称搜索</el-radio>
          </el-radio-group>
        </div>

        <div class="form-item" v-if="searchMode === 'name'">
          <label>名称搜索</label>
          <div class="input-group">
            <el-input
              v-model="nameQuery"
              placeholder="输入场所名称（支持部分匹配）"
              clearable
              @input="type = null"
            >
              <template #append>
                <el-tooltip
                  content="可以输入完整或部分名称，系统会自动匹配包含该名称的场所"
                  placement="top"
                >
                  <el-icon><QuestionFilled /></el-icon>
                </el-tooltip>
              </template>
            </el-input>
            <el-button
              type="primary"
              @click="searchPlaces"
              :loading="loading"
            >
              搜索
            </el-button>
          </div>
        </div>

        <div class="form-item" v-if="searchMode === 'type'">
          <label>场所类型</label>
          <div class="input-group">
            <el-select
              v-model="type"
              placeholder="选择场所类型"
              clearable
              class="type-select"
              @change="nameQuery = ''"
              popper-class="type-select-dropdown"
            >
              <el-option label="全部场所" :value="null" />
              <el-option label="教育类" :value="0" />
              <el-option label="文化类" :value="1" />
              <el-option label="自然类" :value="2" />
              <el-option label="娱乐类" :value="3" />
              <el-option label="交通类" :value="4" />
            </el-select>
            <el-button
              type="primary"
              @click="searchPlaces"
              :loading="loading"
            >
              搜索
            </el-button>
          </div>
        </div>

        <!-- 距离选择器 -->
        <div class="form-item">
          <label>搜索距离 ({{ distance }}米)</label>
          <el-slider
            v-model="distance"
            :min="500"
            :max="5000"
            :step="500"
            show-stops
          />
        </div>
      </div>
    </div>

    <!-- 搜索结果 -->
    <div v-if="showResults" class="results-section">
      <div class="result-count">找到 {{ places.length }} 个场所</div>

      <div class="place-grid">
        <div
          v-for="place in places"
          :key="place.vertex_id"
          class="place-card"
        >
          <div class="place-header">
            <h3>{{ place.name }}</h3>
            <span class="distance-text" :class="{ 'distance-exceed': place.distance > distance }">
              {{ Math.round(place.distance) }}米
              <span v-if="place.distance > distance" class="distance-warning">
                (超出范围)
              </span>
            </span>
          </div>

          <div class="place-content">
            <div class="place-type">
              <span class="type-text">{{ getTypeName(place.type) }}</span>
            </div>

            <div class="place-actions">
              <el-button
                type="primary"
                size="small"
                @click="viewOnMap(place)"
                plain
              >
                在地图上查看
              </el-button>

              <el-button
                type="success"
                size="small"
                @click="planRoute(place)"
                plain
              >
                规划路线
              </el-button>
            </div>
          </div>
        </div>
      </div>

      <!-- 无结果提示 -->
      <el-empty
        v-if="places.length === 0"
        description="未找到符合条件的场所"
      >
        <template #description>
          <div>
            <p>未找到符合条件的场所</p>
            <p v-if="searchMode === 'name'" class="search-tips">
              提示：请尝试输入完整的场所名称，或者使用更短的关键词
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

    // 搜索参数
    const searchMode = ref('type') // 默认使用类型搜索
    const nameQuery = ref('') // 名称搜索字段
    const type = ref(null)
    const distance = ref(1000)
    const defaultCoords = {
      x: 116.3588, // 默认经度（北京邮电大学）
      y: 39.9615   // 默认纬度（北京邮电大学）
    }

    // 数据库中的坐标是整数，范围大约在0-1000之间
    // 而不是经纬度格式，需要进行适当的转换
    // const dbCoords = {
    //   x: 150,
    //   y: 400
    // }

    // 监听搜索模式变化
    watch(searchMode, (newMode) => {
      if (newMode === 'type') {
        nameQuery.value = ''; // 清空名称
      } else if (newMode === 'name') {
        type.value = null; // 清空类型
      }
    })

    // 搜索状态
    const loading = ref(false)
    const places = ref([])
    const showResults = ref(false)

    // 搜索场所
    const searchPlaces = async () => {
      // 验证搜索条件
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
        // 使用合理的搜索半径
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

        // 使用第一个坐标点进行搜索
        let x = searchCoords[0].x
        let y = searchCoords[0].y

        // 构建URL，包含基本参数
        let url = `http://localhost:5000/api/path/spots?x=${x}&y=${y}&distance=${searchDistance}`

        // 根据搜索模式添加不同的参数
        if (searchMode.value === 'type' && type.value !== null) {
          url += `&type=${type.value}`
        } else if (searchMode.value === 'name' && nameQuery.value.trim()) {
          // 确保名称参数正确编码
          const encodedName = encodeURIComponent(nameQuery.value.trim())
          url += `&name=${encodedName}`
          console.log('搜索名称:', nameQuery.value.trim())
          console.log('编码后的名称参数:', encodedName)
        }

        console.log('API请求URL:', url)
        console.log('搜索参数:', {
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

        // 如果是按名称搜索且没有找到结果，使用专门的名称搜索API
        if (data.length === 0 && searchMode.value === 'name') {
          console.log('常规搜索未找到结果，尝试使用专门的名称搜索API...')

          // 使用专门的名称搜索API，传递坐标以便计算距离
          const nameSearchUrl = `http://localhost:5000/api/path/search-by-name?name=${encodeURIComponent(nameQuery.value.trim())}&x=${x}&y=${y}`

          console.log('名称搜索API请求URL:', nameSearchUrl)

          try {
            const nameSearchResponse = await fetch(nameSearchUrl)
            if (nameSearchResponse.ok) {
              const nameSearchData = await nameSearchResponse.json()
              console.log('名称搜索API响应数据:', nameSearchData)

              if (nameSearchData.length > 0) {
                console.log(`名称搜索API找到 ${nameSearchData.length} 个匹配场所`)
                data.push(...nameSearchData)
              } else {
                console.log('名称搜索API未找到匹配场所')

                // 如果专门的API也没找到，尝试获取所有顶点进行匹配
                console.log('尝试获取所有顶点进行匹配...')
                const allVerticesResponse = await fetch(`http://localhost:5000/api/path/all-vertices?limit=1000`)
                const allVerticesData = await allVerticesResponse.json()

                console.log(`数据库中共有 ${allVerticesData.total} 个顶点`)

                // 检查是否有匹配的名称
                const searchName = nameQuery.value.trim().toLowerCase()
                // 打印所有顶点的名称，用于调试
                console.log("所有顶点:", allVerticesData.vertices.map(v => v.name))

                // 查找所有包含搜索词的顶点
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
            console.error('名称搜索API请求失败:', error)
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

        // 如果是按名称搜索，先显示所有匹配的结果，不考虑距离限制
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
          // 按类型搜索时，过滤掉超出用户设定距离的结果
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
        console.error('搜索场所失败:', error)
        ElMessage.error('搜索场所失败: ' + error.message)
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
      planRoute
    }
  }
}
</script>

<style scoped>
.search-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.page-title {
  text-align: center;
  margin-bottom: 30px;
  color: #333;
}

.search-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.1);
  margin-bottom: 30px;
}

.search-form {
  max-width: 600px;
  margin: 0 auto;
}

.form-item {
  margin-bottom: 20px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
  color: #333;
}

.input-group {
  display: flex;
  gap: 10px;
}

.input-group .el-input {
  flex: 1;
}

.type-select {
  width: 100%;
}

.search-mode-group {
  margin-bottom: 10px;
  display: flex;
  justify-content: flex-start;
}

/* 提示图标样式 */
.el-input-group__append .el-icon {
  cursor: pointer;
  color: #909399;
  transition: color 0.3s;
}

.el-input-group__append .el-icon:hover {
  color: #409EFF;
}

/* 类型下拉框样式 */
.type-select-dropdown {
  max-width: 300px;
}

/* 搜索提示样式 */
.search-tips {
  font-size: 0.9em;
  color: #909399;
  margin-top: 10px;
  max-width: 300px;
  margin-left: auto;
  margin-right: auto;
}

.results-section {
  margin-top: 30px;
}

.result-count {
  text-align: center;
  color: #666;
  margin-bottom: 20px;
}

.place-grid {
  display: grid;
  gap: 20px;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
}

.place-card {
  background: white;
  border-radius: 8px;
  padding: 16px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.place-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.place-header h3 {
  margin: 0;
  font-size: 1.1em;
}

.place-type {
  margin-bottom: 10px;
}

.type-text {
  color: #909399;
  font-size: 0.9em;
}

.place-location {
  color: #666;
  font-size: 0.9em;
  margin-bottom: 15px;
}

.place-actions {
  display: flex;
  gap: 10px;
}

.distance-text {
  color: #909399;
  font-size: 0.9em;
}

.distance-exceed {
  color: #E6A23C;
}

.distance-warning {
  font-size: 0.8em;
  margin-left: 4px;
  font-weight: bold;
}

@media (max-width: 768px) {
  .place-grid {
    grid-template-columns: 1fr;
  }

  .input-group {
    flex-direction: column;
  }
}
</style>



