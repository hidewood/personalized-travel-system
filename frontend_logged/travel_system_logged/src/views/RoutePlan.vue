<template>
  <div class="route-planner">
    <!-- 地图容器 -->
    <div id="map-container" class="map-container"></div>

    <!-- 优化后的控制面板 -->
    <div class="planner-panel">
      <div class="panel-header">
        <h2>北京邮电大学导航</h2>
        <div class="panel-toggle" @click="togglePanel">
          <span class="toggle-icon">▶</span>
        </div>
      </div>

      <div class="panel-content">
        <!-- 地点选择区域 -->
        <div class="location-selector">
          <div class="selector-title">选择地点：</div>

          <!-- 起点选择 -->
          <div class="location-item">
            <div class="location-label">起点：</div>
            <div class="location-input">
              <div class="autocomplete-container">
                <input
                  type="text"
                  v-model="startSearchText"
                  @input="filterStartLocations"
                  @focus="showStartSuggestions = true"
                  @blur="handleStartBlur"
                  placeholder="请输入起点"
                  class="location-input-field"
                />
                <div v-if="showStartSuggestions && filteredStartLocations.length > 0" class="suggestions-container">
                  <div
                    v-for="location in filteredStartLocations"
                    :key="'start-'+location.vertex_id"
                    class="suggestion-item"
                    @mousedown="selectStartLocation(location)"
                  >
                    {{ location.label }}
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- 终点选择 -->
          <div class="location-item">
            <div class="location-label">终点：</div>
            <div class="location-input">
              <div class="autocomplete-container">
                <input
                  type="text"
                  v-model="endSearchText"
                  @input="filterEndLocations"
                  @focus="showEndSuggestions = true"
                  @blur="handleEndBlur"
                  placeholder="请输入终点"
                  class="location-input-field"
                />
                <div v-if="showEndSuggestions && filteredEndLocations.length > 0" class="suggestions-container">
                  <div
                    v-for="location in filteredEndLocations"
                    :key="'end-'+location.vertex_id"
                    class="suggestion-item"
                    @mousedown="selectEndLocation(location)"
                  >
                    {{ location.label }}
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="selector-note">
            或者直接在地图上点击选择位置
          </div>

          <!-- 路径规划策略选择 -->
          <div class="strategy-selector">
            <div class="strategy-title">规划策略：</div>
            <div class="strategy-options">
              <div
                class="strategy-option"
                :class="{ active: selectedStrategy === 0 }"
                @click="selectStrategy(0)"
              >
                <span class="strategy-icon">🚗</span>
                <span>最短距离</span>
              </div>
              <div
                class="strategy-option"
                :class="{ active: selectedStrategy === 1 }"
                @click="selectStrategy(1)"
              >
                <span class="strategy-icon">⏱️</span>
                <span>最短时间</span>
              </div>
            </div>
          </div>
        </div>

        <div class="marker-controls">
          <div class="marker-mode">
            <div class="mode-title">地图标记模式：</div>
            <div class="mode-options">
              <div
                class="mode-option"
                :class="{ active: currentMode === 'start' }"
                @click="setMode('start')"
              >
                起点
              </div>
              <div
                class="mode-option"
                :class="{ active: currentMode === 'end' }"
                @click="setMode('end')"
              >
                终点
              </div>
            </div>
          </div>
          <div class="marker-instructions">
            {{ getInstructions() }}
          </div>
        </div>

        <div class="marker-info">
          <div class="marker-item" v-if="startMarker">
            <div class="marker-label">起点：</div>
            <div class="marker-value">{{ startLocationName || formatPosition(startMarker.getPosition()) }}</div>
          </div>
          <div class="marker-item" v-if="endMarker">
            <div class="marker-label">终点：</div>
            <div class="marker-value">{{ endLocationName || formatPosition(endMarker.getPosition()) }}</div>
          </div>
        </div>

        <!-- 交通方式选择 -->
        <div class="transport-mode">
          <div class="mode-title">交通方式：</div>
          <div class="transport-options">
            <div
              v-for="mode in transportModes"
              :key="mode.value"
              class="transport-option"
              :class="{ active: selectedTransportMode === mode.value }"
              @click="selectTransportMode(mode.value)"
            >
              <span class="mode-icon">{{ mode.icon }}</span>
              <span>{{ mode.label }}</span>
            </div>
          </div>
        </div>

        <!-- 路线信息 -->
        <div class="route-info">
          <div class="route-stats">
            <div class="stat-item">
              <span class="stat-label">距离：</span>
              <span class="stat-value">{{ routeDistance }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">预计时间：</span>
              <span class="stat-value">{{ routeDuration }}</span>
            </div>
          </div>

          <!-- 路线详情 -->
          <div v-if="routeSteps.length > 0" class="route-steps">
            <div class="steps-title">路线详情：</div>
            <div class="steps-list">
              <div v-for="(step, index) in routeSteps" :key="index" class="step-item">
                <div class="step-number">{{ index + 1 }}</div>
                <div class="step-content">{{ step }}</div>
              </div>
            </div>
          </div>

          <div class="action-buttons">
            <button @click="calculateRoute" class="action-btn calculate-btn" :disabled="!canCalculate">
              高德规划路线
            </button>
            <button @click="calculateBackendRoute" class="action-btn calculate-btn backend-btn" :disabled="!canCalculateBackend">
              系统规划路线
            </button>
            <button @click="startNavigation" class="action-btn navigate-btn" :disabled="!canCalculate">
              开始导航
            </button>
            <button @click="clearMarkers" class="action-btn clear-btn">
              清除标记
            </button>
          </div>

          <!-- 调试信息 -->
          <div class="debug-info" v-if="showDebugInfo">
            <div class="debug-title">调试信息：</div>
            <div class="debug-item">
              <span class="debug-label">起点ID:</span>
              <span class="debug-value">{{ selectedStartId || '未选择' }}</span>
            </div>
            <div class="debug-item">
              <span class="debug-label">终点ID:</span>
              <span class="debug-value">{{ selectedEndId || '未选择' }}</span>
            </div>
            <div class="debug-item">
              <span class="debug-label">策略:</span>
              <span class="debug-value">{{ selectedStrategy === 0 ? '最短距离' : '最短时间' }}</span>
            </div>
            <div class="debug-item">
              <span class="debug-label">系统规划按钮状态:</span>
              <span class="debug-value">{{ canCalculateBackend ? '启用' : '禁用' }}</span>
            </div>
            <button @click="showDebugInfo = false" class="debug-close">关闭</button>
          </div>

          <div class="debug-toggle" @click="showDebugInfo = !showDebugInfo">
            {{ showDebugInfo ? '隐藏调试' : '显示调试' }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onBeforeUnmount, ref, computed } from 'vue'
import AMapLoader from '@amap/amap-jsapi-loader'
import axios from 'axios'

// 创建地图实例和标记点的引用
const mapInstance = ref(null)
const startMarker = ref(null)
const endMarker = ref(null)
const polyline = ref(null)
const currentMode = ref('start') // 'start' 或 'end'
const routeDistance = ref('0 米')
const straightDistance = ref('0 米')
const routeDuration = ref('0 分钟')
const routeSteps = ref([])
const selectedTransportMode = ref('driving')
const hasRoute = ref(false)

// 地点选择相关
const locations = ref([])
const selectedStartId = ref('')
const selectedEndId = ref('')
const startLocationName = ref('')
const endLocationName = ref('')
const isLoading = ref(false)
const backendRoutePath = ref([])

// 自动完成相关
const startSearchText = ref('')
const endSearchText = ref('')
const filteredStartLocations = ref([])
const filteredEndLocations = ref([])
const showStartSuggestions = ref(false)
const showEndSuggestions = ref(false)

// 路径规划策略
const selectedStrategy = ref(0) // 0: 最短距离, 1: 最短时间

// 调试相关
const showDebugInfo = ref(false)

// 计算属性：是否可以使用后端算法计算路线
const canCalculateBackend = computed(() => {
  return selectedStartId.value && selectedEndId.value
})

// 交通方式选项
const transportModes = [
  { label: '驾车', value: 'driving', icon: '🚗' },
  { label: '步行', value: 'walking', icon: '🚶' },
  { label: '骑行', value: 'riding', icon: '🚲' },
  // { label: '公共交通', value: 'transit', icon: '🚌' }
]

// 计算属性：是否可以计算距离
const canCalculate = computed(() => {
  return startMarker.value && endMarker.value
})

// 选择交通方式
const selectTransportMode = (mode) => {
  selectedTransportMode.value = mode
  // 如果已经有起点和终点，自动重新计算路线
  if (canCalculate.value && hasRoute.value) {
    calculateRoute()
  }
}

// 设置当前标记模式
const setMode = (mode) => {
  currentMode.value = mode
}

// 获取当前操作指引
const getInstructions = () => {
  if (!startMarker.value && currentMode.value === 'start') {
    return '请在地图上点击选择起点'
  } else if (!endMarker.value && currentMode.value === 'end') {
    return '请在地图上点击选择终点'
  } else if (startMarker.value && endMarker.value) {
    return '点击"计算距离"查看两点间距离'
  } else {
    return `请选择${currentMode.value === 'start' ? '起点' : '终点'}`
  }
}

// 格式化坐标显示
const formatPosition = (position) => {
  if (!position) return ''
  return `经度: ${position.lng.toFixed(4)}, 纬度: ${position.lat.toFixed(4)}`
}

// 切换面板展开/收起
const togglePanel = () => {
  const panel = document.querySelector('.planner-panel')
  panel.classList.toggle('panel-collapsed')
}

// 在地图上添加标记
const addMarker = (position, type) => {
  try {
    // 如果已经有标记，先移除
    if (type === 'start' && startMarker.value) {
      mapInstance.value.remove(startMarker.value)
    } else if (type === 'end' && endMarker.value) {
      mapInstance.value.remove(endMarker.value)
    }

    // 创建标记 - 使用最简单的方式创建标记
    const marker = new window.AMap.Marker({
      position: position,
      title: type === 'start' ? '起点' : '终点'
    });

    // 添加到地图
    mapInstance.value.add(marker)

    // 保存标记引用
    if (type === 'start') {
      startMarker.value = marker

      // 如果是通过地图点击添加的标记，尝试查找最近的地点作为起点ID
      if (!selectedStartId.value) {
        findNearestLocation(position, 'start')
      }

      // 直接显示经纬度信息（如果没有通过findNearestLocation设置）
      if (!startLocationName.value) {
        startLocationName.value = `直接选择的点 (经度: ${position.lng.toFixed(14)}, 纬度: ${position.lat.toFixed(14)})`
      }
    } else {
      endMarker.value = marker

      // 如果是通过地图点击添加的标记，尝试查找最近的地点作为终点ID
      if (!selectedEndId.value) {
        findNearestLocation(position, 'end')
      }

      // 直接显示经纬度信息（如果没有通过findNearestLocation设置）
      if (!endLocationName.value) {
        endLocationName.value = `直接选择的点 (经度: ${position.lng.toFixed(14)}, 纬度: ${position.lat.toFixed(14)})`
      }
    }

    // 如果两个标记都存在，自动切换到另一个模式
    if (type === 'start' && !endMarker.value) {
      currentMode.value = 'end'
    } else if (type === 'end' && !startMarker.value) {
      currentMode.value = 'start'
    }

    // 如果已有连线，移除
    if (polyline.value) {
      mapInstance.value.remove(polyline.value)
      polyline.value = null
      routeDistance.value = '0 米'
      straightDistance.value = '0 米'
    }
  } catch (error) {
    console.error('添加标记错误:', error)
  }
}

// 根据公式计算经纬度
const calculateCoordinates = (x, y) => {
  // 经度 = 116.35526546085191 + 0.00001026514696 * Y坐标
  // 纬度 = 39.95804755710804 + 0.00000923342117 * X坐标
  const longitude = 116.35526546085191 + 0.000010265146964114 * x
  const latitude = 39.95804755710804 + 0.0000091118507731447 * y

  return {
    lng: longitude,
    lat: latitude
  }
}

// 查找最近的地点
const findNearestLocation = (position, type) => {
  if (!locations.value || locations.value.length === 0) {
    console.warn('没有可用的地点数据')
    return
  }

  // 计算与所有地点的距离
  const locationsWithDistance = locations.value.map(location => {
    // 使用公式计算经纬度
    const coordinates = calculateCoordinates(location.x, location.y)
    const locLng = coordinates.lng
    const locLat = coordinates.lat

    // 计算距离
    const distance = calculateDistance(
      position.lng, position.lat,
      locLng, locLat
    )

    return {
      ...location,
      distance,
      lng: locLng,
      lat: locLat
    }
  })

  // 按距离排序
  locationsWithDistance.sort((a, b) => a.distance - b.distance)

  // 获取最近的地点
  const nearest = locationsWithDistance[0]

  if (nearest) {
    console.log(`找到最近的${type === 'start' ? '起点' : '终点'}:`, nearest.label, '距离:', nearest.distance.toFixed(2), '米')
    console.log(`坐标: X=${nearest.x}, Y=${nearest.y}, 经度=${nearest.lng.toFixed(14)}, 纬度=${nearest.lat.toFixed(14)}`)

    // 设置ID和名称
    if (type === 'start') {
      selectedStartId.value = nearest.vertex_id
      startLocationName.value = `${nearest.label} (X: ${nearest.x}, Y: ${nearest.y}, 经度: ${nearest.lng.toFixed(14)}, 纬度: ${nearest.lat.toFixed(14)})`
      startSearchText.value = nearest.label
    } else {
      selectedEndId.value = nearest.vertex_id
      endLocationName.value = `${nearest.label} (X: ${nearest.x}, Y: ${nearest.y}, 经度: ${nearest.lng.toFixed(14)}, 纬度: ${nearest.lat.toFixed(14)})`
      endSearchText.value = nearest.label
    }
  }
}

// 计算两点之间的距离（米）
const calculateDistance = (lng1, lat1, lng2, lat2) => {
  // 将经纬度转换为弧度
  const toRadians = (degree) => degree * Math.PI / 180
  const radLat1 = toRadians(lat1)
  const radLng1 = toRadians(lng1)
  const radLat2 = toRadians(lat2)
  const radLng2 = toRadians(lng2)

  // 地球半径（米）
  const R = 6371000

  // Haversine 公式计算球面距离
  const dLat = radLat2 - radLat1
  const dLng = radLng2 - radLng1
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(radLat1) * Math.cos(radLat2) *
            Math.sin(dLng/2) * Math.sin(dLng/2)
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a))

  return R * c
}

// 计算路线
const calculateRoute = () => {
  if (!startMarker.value || !endMarker.value) {
    alert('请先选择起点和终点')
    return
  }

  const startPos = startMarker.value.getPosition()
  const endPos = endMarker.value.getPosition()

  // 计算直线距离 - 使用简单的球面距离计算
  // 将经纬度转换为弧度
  const toRadians = (degree) => degree * Math.PI / 180
  const lat1 = toRadians(startPos.lat)
  const lon1 = toRadians(startPos.lng)
  const lat2 = toRadians(endPos.lat)
  const lon2 = toRadians(endPos.lng)

  // 地球半径（米）
  const R = 6371000

  // Haversine 公式计算球面距离
  const dLat = lat2 - lat1
  const dLon = lon2 - lon1
  const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1) * Math.cos(lat2) *
            Math.sin(dLon/2) * Math.sin(dLon/2)
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a))
  const distance = R * c

  straightDistance.value = distance < 1000 ? `${distance.toFixed(0)} 米` : `${(distance / 1000).toFixed(2)} 公里`

  // 清除现有路线
  if (polyline.value) {
    mapInstance.value.remove(polyline.value)
    polyline.value = null
  }

  try {
    // 显示加载中状态
    routeDistance.value = '计算中...'
    routeDuration.value = '计算中...'
    routeSteps.value = []

    // 简化版本 - 只使用驾车路线规划
    const driving = new window.AMap.Driving({
      policy: window.AMap.DrivingPolicy.LEAST_TIME
    })

    // 搜索路线
    driving.search(
      new window.AMap.LngLat(startPos.lng, startPos.lat),
      new window.AMap.LngLat(endPos.lng, endPos.lat),
      (status, result) => {
        if (status === 'complete' && result.routes && result.routes.length > 0) {
          const route = result.routes[0]

          // 更新距离和时间
          const distance = route.distance
          routeDistance.value = distance < 1000 ? `${distance} 米` : `${(distance / 1000).toFixed(2)} 公里`

          // 转换时间（秒）为更友好的格式
          const duration = route.time
          if (duration < 60) {
            routeDuration.value = `${duration} 秒`
          } else if (duration < 3600) {
            routeDuration.value = `${Math.floor(duration / 60)} 分钟`
          } else {
            const hours = Math.floor(duration / 3600)
            const minutes = Math.floor((duration % 3600) / 60)
            routeDuration.value = `${hours} 小时 ${minutes} 分钟`
          }

          // 提取路线步骤
          const steps = []
          if (route.steps && route.steps.length > 0) {
            route.steps.forEach(step => {
              if (step.instruction) {
                steps.push(step.instruction)
              }
            })
          }
          routeSteps.value = steps.length > 0 ? steps : ['按照地图上的路线行驶']

          // 绘制路线
          try {
            polyline.value = new window.AMap.Polyline({
              path: route.path,
              strokeColor: '#3498db',
              strokeWeight: 6,
              strokeOpacity: 0.8,
              strokeStyle: 'solid',
              lineJoin: 'round'
            })

            mapInstance.value.add(polyline.value)

            // 调整视图以包含整个路线
            mapInstance.value.setFitView([startMarker.value, endMarker.value, polyline.value])
          } catch (drawError) {
            console.error('绘制路线错误:', drawError)
            // 绘制简单直线作为备选
            drawStraightLine(startPos, endPos)
          }

          // 标记已有路线
          hasRoute.value = true
        } else {
          // 路线规划失败，显示直线距离
          routeDistance.value = straightDistance.value + ' (直线距离)'
          routeDuration.value = '无法估算'
          routeSteps.value = ['无法获取详细路线信息']

          // 绘制直线
          drawStraightLine(startPos, endPos)
          hasRoute.value = false
        }
      }
    )
  } catch (error) {
    console.error('路线规划错误:', error)
    routeDistance.value = straightDistance.value + ' (直线距离)'
    routeDuration.value = '无法估算'
    routeSteps.value = ['无法获取详细路线信息']

    // 绘制直线
    drawStraightLine(startPos, endPos)
    hasRoute.value = false
  }
}

// 绘制直线连接两点
const drawStraightLine = (startPos, endPos) => {
  try {
    polyline.value = new window.AMap.Polyline({
      path: [startPos, endPos],
      strokeColor: '#ff4d4f',
      strokeWeight: 4,
      strokeOpacity: 0.8,
      strokeStyle: 'dashed',
      lineJoin: 'round'
    })

    mapInstance.value.add(polyline.value)
    mapInstance.value.setFitView([startMarker.value, endMarker.value])
  } catch (error) {
    console.error('绘制直线错误:', error)
  }
}

// 开始导航
const startNavigation = () => {
  if (!startMarker.value || !endMarker.value) {
    alert('请先选择起点和终点')
    return
  }

  try {
    const startPos = startMarker.value.getPosition()
    const endPos = endMarker.value.getPosition()

    // 简化版本 - 只使用驾车导航
    // 构建高德导航 URL
    const navigationUrl = `https://uri.amap.com/navigation?from=${startPos.lng},${startPos.lat},起点&to=${endPos.lng},${endPos.lat},终点&mode=car&callnative=1`

    // 打开导航链接
    window.open(navigationUrl, '_blank')
  } catch (error) {
    console.error('启动导航错误:', error)
    alert('启动导航失败，请稍后再试')
  }
}

// 清除所有标记
const clearMarkers = () => {
  if (startMarker.value) {
    mapInstance.value.remove(startMarker.value)
    startMarker.value = null
  }

  if (endMarker.value) {
    mapInstance.value.remove(endMarker.value)
    endMarker.value = null
  }

  if (polyline.value) {
    mapInstance.value.remove(polyline.value)
    polyline.value = null
  }

  // 清除输入框和选择状态
  startSearchText.value = ''
  endSearchText.value = ''
  selectedStartId.value = ''
  selectedEndId.value = ''
  startLocationName.value = ''
  endLocationName.value = ''
  filteredStartLocations.value = []
  filteredEndLocations.value = []
  selectedStrategy.value = 0 // 重置为最短距离策略

  routeDistance.value = '0 米'
  straightDistance.value = '0 米'
  routeSteps.value = []
  currentMode.value = 'start'
  hasRoute.value = false
}

// 获取所有地点数据
const fetchLocations = async () => {
  try {
    isLoading.value = true
    const response = await axios.get('http://localhost:5000/api/path/vertices')
    if (response.status === 200) {
      locations.value = response.data
      console.log('获取到地点数据:', locations.value.length, '个地点')
    } else {
      console.error('获取地点数据失败:', response.statusText)
    }
  } catch (error) {
    console.error('获取地点数据错误:', error)
  } finally {
    isLoading.value = false
  }
}

// 过滤起点位置
const filterStartLocations = () => {
  if (!startSearchText.value.trim()) {
    filteredStartLocations.value = []
    return
  }

  const searchText = startSearchText.value.toLowerCase().trim()
  filteredStartLocations.value = locations.value.filter(location =>
    location.label && location.label.toLowerCase().includes(searchText)
  ).slice(0, 10) // 限制最多显示10个结果
}

// 过滤终点位置
const filterEndLocations = () => {
  if (!endSearchText.value.trim()) {
    filteredEndLocations.value = []
    return
  }

  const searchText = endSearchText.value.toLowerCase().trim()
  filteredEndLocations.value = locations.value.filter(location =>
    location.label && location.label.toLowerCase().includes(searchText)
  ).slice(0, 10) // 限制最多显示10个结果
}

// 选择起点
const selectStartLocation = (location) => {
  selectedStartId.value = location.vertex_id
  startSearchText.value = location.label
  showStartSuggestions.value = false

  // 使用公式计算经纬度
  const coordinates = calculateCoordinates(location.x, location.y)

  // 在地图上标记位置
  const position = new window.AMap.LngLat(coordinates.lng, coordinates.lat)
  addMarker(position, 'start')

  // 显示经纬度信息
  console.log(`起点坐标: X=${location.x}, Y=${location.y}, 经度=${coordinates.lng.toFixed(14)}, 纬度=${coordinates.lat.toFixed(14)}`)
  startLocationName.value = `${location.label} (X: ${location.x}, Y: ${location.y}, 经度: ${coordinates.lng.toFixed(14)}, 纬度: ${coordinates.lat.toFixed(14)})`
}

// 选择终点
const selectEndLocation = (location) => {
  selectedEndId.value = location.vertex_id
  endSearchText.value = location.label
  showEndSuggestions.value = false

  // 使用公式计算经纬度
  const coordinates = calculateCoordinates(location.x, location.y)

  // 在地图上标记位置
  const position = new window.AMap.LngLat(coordinates.lng, coordinates.lat)
  addMarker(position, 'end')

  // 显示经纬度信息
  console.log(`终点坐标: X=${location.x}, Y=${location.y}, 经度=${coordinates.lng.toFixed(14)}, 纬度=${coordinates.lat.toFixed(14)}`)
  endLocationName.value = `${location.label} (X: ${location.x}, Y: ${location.y}, 经度: ${coordinates.lng.toFixed(14)}, 纬度: ${coordinates.lat.toFixed(14)})`
}

// 处理起点输入框失焦事件
const handleStartBlur = () => {
  // 延迟关闭建议列表，以便点击建议项时能够触发点击事件
  setTimeout(() => {
    showStartSuggestions.value = false

    // 如果没有选择任何地点但有输入文本，尝试匹配最接近的地点
    if (!selectedStartId.value && startSearchText.value.trim()) {
      const matchedLocation = locations.value.find(loc =>
        loc.label && loc.label.toLowerCase() === startSearchText.value.toLowerCase().trim()
      )

      if (matchedLocation) {
        selectStartLocation(matchedLocation)
      }
    }
  }, 200)
}

// 处理终点输入框失焦事件
const handleEndBlur = () => {
  // 延迟关闭建议列表，以便点击建议项时能够触发点击事件
  setTimeout(() => {
    showEndSuggestions.value = false

    // 如果没有选择任何地点但有输入文本，尝试匹配最接近的地点
    if (!selectedEndId.value && endSearchText.value.trim()) {
      const matchedLocation = locations.value.find(loc =>
        loc.label && loc.label.toLowerCase() === endSearchText.value.toLowerCase().trim()
      )

      if (matchedLocation) {
        selectEndLocation(matchedLocation)
      }
    }
  }, 200)
}

// 选择路径规划策略
const selectStrategy = (strategy) => {
  selectedStrategy.value = strategy
  console.log(`已选择策略: ${strategy === 0 ? '最短距离' : '最短时间'}`)
}

// 使用后端算法计算路线
const calculateBackendRoute = async () => {
  console.log('开始计算后端路线...')
  console.log('起点ID:', selectedStartId.value)
  console.log('终点ID:', selectedEndId.value)
  console.log('策略:', selectedStrategy.value)

  if (!selectedStartId.value || !selectedEndId.value) {
    alert('请先选择起点和终点')
    return
  }

  try {
    isLoading.value = true
    routeDistance.value = '计算中...'
    routeDuration.value = '计算中...'
    routeSteps.value = []

    const requestData = {
      start_id: parseInt(selectedStartId.value),
      end_id: parseInt(selectedEndId.value),
      strategy: selectedStrategy.value // 使用选定的策略
    }

    console.log('发送请求数据:', requestData)

    // 调用后端路径规划API
    const response = await axios.post('http://localhost:5000/api/path/plan', requestData)

    if (response.status === 200 && response.data) {
      console.log('后端路径规划结果:', response.data)

      // 处理路径数据
      if (response.data.path && response.data.vertexes) {
        // 保存路径数据
        backendRoutePath.value = response.data.path

        // 更新距离信息
        const distance = response.data.total_distance || 0
        routeDistance.value = distance < 1000 ? `${distance} 米` : `${(distance / 1000).toFixed(2)} 公里`

        // 估算时间（假设平均速度为4km/h步行）
        const timeInMinutes = Math.round((distance / 1000) / 4 * 60)
        routeDuration.value = timeInMinutes < 60
          ? `${timeInMinutes} 分钟`
          : `${Math.floor(timeInMinutes / 60)} 小时 ${timeInMinutes % 60} 分钟`

        // 生成路径步骤说明
        const steps = []
        const vertices = response.data.vertexes

        // 添加起点
        const startVertex = vertices.find(v => v.vertex_id === backendRoutePath.value[0])
        if (startVertex) {
          steps.push(`从 ${startVertex.label || '起点'} 出发`)
        }

        // 添加中间路径点
        for (let i = 1; i < backendRoutePath.value.length; i++) {
          const vertex = vertices.find(v => v.vertex_id === backendRoutePath.value[i])
          if (vertex) {
            steps.push(`前往 ${vertex.label || `地点${i}`}`)
          }
        }

        // 如果没有步骤，添加一个默认步骤
        if (steps.length === 0) {
          steps.push('按照地图上的路线行驶')
        }

        routeSteps.value = steps

        // 在地图上绘制路径
        drawPathOnMap(vertices, backendRoutePath.value)

        hasRoute.value = true
      } else {
        routeSteps.value = ['无法获取详细路线信息']
        routeDistance.value = '无法计算'
        routeDuration.value = '无法估算'
        hasRoute.value = false
      }
    } else {
      console.error('路径规划失败:', response.statusText)
      routeSteps.value = ['路径规划失败，请稍后再试']
      routeDistance.value = '无法计算'
      routeDuration.value = '无法估算'
      hasRoute.value = false
    }
  } catch (error) {
    console.error('路径规划错误:', error)
    routeSteps.value = ['路径规划出错，请稍后再试']
    routeDistance.value = '无法计算'
    routeDuration.value = '无法估算'
    hasRoute.value = false
  } finally {
    isLoading.value = false
  }
}

// 在地图上绘制路径
const drawPathOnMap = (vertices, path) => {
  try {
    // 清除现有路线
    if (polyline.value) {
      mapInstance.value.remove(polyline.value)
      polyline.value = null
    }

    // 构建路径点数组
    const pathPoints = []
    for (const vertexId of path) {
      const vertex = vertices.find(v => v.vertex_id === vertexId)
      if (vertex) {
        // 使用公式计算经纬度
        const coordinates = calculateCoordinates(vertex.x, vertex.y)
        pathPoints.push(new window.AMap.LngLat(coordinates.lng, coordinates.lat))
      }
    }

    if (pathPoints.length < 2) {
      console.error('路径点不足，无法绘制路线')
      return
    }

    // 创建折线
    polyline.value = new window.AMap.Polyline({
      path: pathPoints,
      strokeColor: '#3498db',
      strokeWeight: 6,
      strokeOpacity: 0.8,
      strokeStyle: 'solid',
      lineJoin: 'round'
    })

    // 添加到地图
    mapInstance.value.add(polyline.value)

    // 调整视图以包含整个路线
    mapInstance.value.setFitView([startMarker.value, endMarker.value, polyline.value])
  } catch (error) {
    console.error('绘制路径错误:', error)
  }
}

onMounted(() => {
  // 使用 setTimeout 确保 DOM 已经完全渲染
  setTimeout(async () => {
    try {
      console.log('开始加载高德地图 API...')

      // 加载高德地图 API 及所有必要的插件
      window.AMap = await AMapLoader.load({
        key: '9ac93278af733b48f3c31aacb870082f',
        version: '2.0',
        plugins: ['AMap.ToolBar', 'AMap.Scale']
      })

      // 分步加载其他插件，避免一次性加载过多插件导致错误
      await new Promise(resolve => setTimeout(resolve, 300))

      try {
        // 加载导航相关插件
        await window.AMap.plugin(['AMap.Driving'])
        await window.AMap.plugin(['AMap.Walking'])
        await window.AMap.plugin(['AMap.Riding'])
        await window.AMap.plugin(['AMap.Transfer'])
      } catch (pluginError) {
        console.error('加载导航插件失败:', pluginError)
      }

      console.log('高德地图 API 加载成功')

      // 检查地图容器是否存在
      const mapContainer = document.getElementById('map-container')
      if (!mapContainer) {
        console.error('找不到地图容器元素')
        return
      }

      // 创建地图实例并保存引用
      mapInstance.value = new window.AMap.Map('map-container', {
        center: [116.3588, 39.9615], // 北京邮电大学坐标
        zoom: 17,
        viewMode: '2D',
        mapStyle: 'amap://styles/normal'
      })

      // 添加控件
      mapInstance.value.addControl(new window.AMap.ToolBar())
      mapInstance.value.addControl(new window.AMap.Scale())

      console.log('地图实例创建成功')

      // 添加点击事件监听器
      mapInstance.value.on('click', (e) => {
        // 根据当前模式添加标记
        addMarker(e.lnglat, currentMode.value)
      })

      // 获取所有地点数据
      await fetchLocations()

      console.log('地图点击事件监听器和地点数据加载成功')
    } catch (error) {
      console.error('地图加载失败:', error)
    }
  }, 500) // 延迟 500ms 确保 DOM 已渲染
})

onBeforeUnmount(() => {
  // 正确销毁地图实例
  if (mapInstance.value) {
    mapInstance.value.destroy()
  }
})
</script>

<style scoped>
#map-container {
  width: 100%;
  height: 100vh;
  touch-action: pan-y; /* 允许垂直滚动 */
}

.route-planner {
  display: flex;
  height: 100vh; /* 确保容器高度 */
  overflow: hidden;
}

.map-container {
  flex: 1;
  height: 100%; /* 必须设置有效高度 */
  min-height: 600px; /* 最小高度保障 */
  border-radius: 10px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
}

.planner-panel {
  width: 350px;
  background: linear-gradient(to right, #f8f9fa, #e9ecef);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  padding: 15px;
  transition: width 0.3s ease;
  overflow-x: hidden; /* 移除滚动条 */
  box-shadow: -2px 0 15px rgba(0,0,0,0.1);
  z-index: 10;
}

.panel-collapsed {
  width: 80px;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #e0e0e0;
}

.panel-header h2 {
  margin: 0;
  font-size: 1.4rem;
  color: #333;
}

.panel-toggle {
  cursor: pointer;
  font-size: 1.2rem;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #f0f0f0;
  transition: all 0.2s;
}

.panel-toggle:hover {
  background: #e0e0e0;
}

/* 标记模式控制 */
.marker-controls {
  margin-bottom: 20px;
  padding: 15px;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.marker-mode {
  margin-bottom: 15px;
}

.mode-title {
  font-weight: 500;
  margin-bottom: 10px;
  color: #555;
}

.mode-options {
  display: flex;
  gap: 10px;
}

.mode-option {
  flex: 1;
  padding: 10px;
  text-align: center;
  border-radius: 6px;
  background: #f5f5f5;
  cursor: pointer;
  transition: all 0.2s;
  border: 2px solid transparent;
}

.mode-option:hover {
  background: #e9e9e9;
}

.mode-option.active {
  background: #e6f7ff;
  border-color: #1890ff;
  color: #1890ff;
  font-weight: 500;
}

.marker-instructions {
  padding: 10px;
  background: #fffbe6;
  border-radius: 6px;
  color: #5c3c00;
  font-size: 0.9rem;
  text-align: center;
}

/* 地点选择器样式 */
.location-selector {
  margin-bottom: 20px;
  padding: 15px;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.selector-title {
  font-weight: 500;
  margin-bottom: 15px;
  color: #555;
}

.location-item {
  display: flex;
  align-items: center;
  margin-bottom: 12px;
}

.location-label {
  width: 60px;
  font-weight: 500;
  color: #555;
}

.location-input {
  flex: 1;
}

.location-input-field {
  width: 100%;
  padding: 8px 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: #f9f9f9;
  font-size: 0.9rem;
  color: #333;
}

.location-input-field:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.autocomplete-container {
  position: relative;
  width: 100%;
}

.suggestions-container {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  max-height: 200px;
  overflow-y: auto;
  background: white;
  border: 1px solid #ddd;
  border-radius: 0 0 6px 6px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  z-index: 100;
}

.suggestion-item {
  padding: 8px 12px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.suggestion-item:hover {
  background-color: #f0f7ff;
}

.suggestion-item:not(:last-child) {
  border-bottom: 1px solid #f0f0f0;
}

.selector-note {
  margin-top: 10px;
  font-size: 0.85rem;
  color: #888;
  text-align: center;
  font-style: italic;
}

/* 策略选择器样式 */
.strategy-selector {
  margin-top: 15px;
  padding-top: 15px;
  border-top: 1px dashed #e0e0e0;
}

.strategy-title {
  font-weight: 500;
  margin-bottom: 10px;
  color: #555;
}

.strategy-options {
  display: flex;
  gap: 10px;
}

.strategy-option {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 10px;
  border-radius: 8px;
  background: #f5f5f5;
  cursor: pointer;
  transition: all 0.2s;
  border: 2px solid transparent;
}

.strategy-option .strategy-icon {
  font-size: 1.3rem;
  margin-bottom: 5px;
}

.strategy-option:hover {
  background: #e9e9e9;
  transform: translateY(-2px);
}

.strategy-option.active {
  background: #e6f7ff;
  border-color: #1890ff;
  color: #1890ff;
  font-weight: 500;
}

/* 交通方式选择 */
.transport-mode {
  margin-bottom: 20px;
  padding: 15px;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.transport-options {
  display: flex;
  gap: 5px; /* 进一步减小间距 */
  margin-top: 10px;
  flex-wrap: wrap; /* 允许在必要时换行 */
}

.transport-option {
  flex: 1 1 0; /* 允许按钮灵活伸缩，但基础大小为0 */
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 8px 4px; /* 减小内边距 */
  border-radius: 8px;
  background: #f5f5f5;
  cursor: pointer;
  transition: all 0.2s;
  border: 2px solid transparent;
  min-width: 60px; /* 减小最小宽度 */
}

.transport-option .mode-icon {
  font-size: 1.5rem;
  margin-bottom: 5px;
  display: block;
}

.transport-option span {
  font-size: 0.85rem; /* 稍微减小字体大小 */
  text-align: center;
  width: 100%;
  display: block;
}

.transport-option:hover {
  background: #e9e9e9;
  transform: translateY(-2px);
}

.transport-option.active {
  background: #e6f7ff;
  border-color: #1890ff;
  color: #1890ff;
}

/* 为公共交通按钮设置特殊样式 */
.transport-option:nth-child(4) {
  min-width: 70px; /* 调整为适合容器的宽度 */
  flex-grow: 1.2; /* 给予稍微多一点的增长空间 */
}

/* 路线步骤样式 */
.route-steps {
  margin-top: 15px;
  margin-bottom: 15px;
  background: white;
  border-radius: 10px;
  padding: 15px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.steps-title {
  font-weight: 500;
  margin-bottom: 10px;
  color: #555;
}

.steps-list {
  max-height: 200px;
  overflow-y: auto;
}

.step-item {
  display: flex;
  margin-bottom: 8px;
  padding-bottom: 8px;
  border-bottom: 1px solid #f0f0f0;
}

.step-number {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: #1890ff;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  margin-right: 10px;
  flex-shrink: 0;
}

.step-content {
  flex: 1;
  font-size: 0.9rem;
  color: #333;
  line-height: 1.4;
}

/* 标记信息 */
.marker-info {
  margin-bottom: 20px;
}

.marker-item {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
  padding: 10px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}

.marker-label {
  font-weight: 500;
  color: #555;
  width: 60px;
}

.marker-value {
  flex: 1;
  font-size: 0.9rem;
  color: #666;
  word-break: break-all;
}

/* 路线信息 */
.route-info {
  margin-top: 20px;
}

.route-stats {
  display: flex;
  justify-content: space-between;
  margin-bottom: 15px;
  padding: 15px;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-label {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.stat-value {
  color: #333;
  font-weight: 500;
  font-size: 1.1rem;
}

/* 按钮样式 */
.action-buttons {
  display: flex;
  gap: 10px;
}

.action-btn {
  flex: 1;
  padding: 12px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.2s;
}

.calculate-btn {
  background: linear-gradient(135deg, #4a90e2, #63b3ed);
  color: white;
}

.calculate-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.3);
}

.calculate-btn:disabled {
  background: #cccccc;
  cursor: not-allowed;
  opacity: 0.7;
}

.backend-btn {
  background: linear-gradient(135deg, #722ed1, #9254de);
  color: white;
}

.backend-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(114, 46, 209, 0.3);
}

/* 调试信息样式 */
.debug-info {
  margin-top: 15px;
  padding: 15px;
  background: #f8f9fa;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  position: relative;
}

.debug-title {
  font-weight: 500;
  margin-bottom: 10px;
  color: #555;
}

.debug-item {
  margin-bottom: 8px;
  display: flex;
}

.debug-label {
  font-weight: 500;
  color: #666;
  width: 120px;
}

.debug-value {
  color: #333;
}

.debug-close {
  position: absolute;
  top: 10px;
  right: 10px;
  background: none;
  border: none;
  color: #999;
  cursor: pointer;
  font-size: 0.8rem;
}

.debug-toggle {
  margin-top: 10px;
  text-align: center;
  font-size: 0.8rem;
  color: #999;
  cursor: pointer;
  text-decoration: underline;
}

.debug-toggle:hover {
  color: #666;
}

.navigate-btn {
  background: linear-gradient(135deg, #52c41a, #73d13d);
  color: white;
}

.navigate-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(82, 196, 26, 0.3);
}

.navigate-btn:disabled {
  background: #cccccc;
  cursor: not-allowed;
  opacity: 0.7;
}

.clear-btn {
  background: #f5f5f5;
  color: #666;
  border: 1px solid #ddd;
}

.clear-btn:hover {
  background: #e9e9e9;
}

/* 信息窗口 */
.info-window {
  background: white;
  padding: 12px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.15);
  max-width: 250px;
}

.info-window h3 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 1rem;
}

.info-window p {
  margin: 5px 0;
  color: #666;
  font-size: 0.9rem;
}

/* 路线动画 */
.polyline-animate {
  animation: pathDraw 1.5s ease-out forwards;
}

@keyframes pathDraw {
  from {
    stroke-dashoffset: 1000;
    opacity: 0;
  }
  to {
    stroke-dashoffset: 0;
    opacity: 1;
  }
}
</style>