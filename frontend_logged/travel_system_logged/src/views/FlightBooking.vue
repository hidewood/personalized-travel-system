<template>
  <div class="flight-booking">
    <h1 class="page-title">机票预订</h1>

    <!-- 搜索表单 -->
    <div class="search-form-container">
      <el-form :model="searchForm" label-position="top" class="search-form">
        <el-row :gutter="20">
          <!-- 行程类型 -->
          <el-col :xs="24" :sm="24" :md="24" :lg="24">
            <el-form-item>
              <el-radio-group v-model="searchForm.tripType" class="trip-type-group">
                <el-radio-button label="roundTrip">往返</el-radio-button>
                <el-radio-button label="oneWay">单程</el-radio-button>
                <el-radio-button label="multiCity">多程</el-radio-button>
              </el-radio-group>
            </el-form-item>
          </el-col>

          <!-- 出发地和目的地 -->
          <el-col :xs="24" :sm="12" :md="8" :lg="8">
            <el-form-item label="出发城市">
              <el-autocomplete
                v-model="searchForm.departureCity"
                :fetch-suggestions="queryCity"
                placeholder="请输入出发城市"
                class="full-width"
              ></el-autocomplete>
            </el-form-item>
          </el-col>

          <el-col :xs="24" :sm="12" :md="8" :lg="8">
            <el-form-item label="到达城市">
              <el-autocomplete
                v-model="searchForm.arrivalCity"
                :fetch-suggestions="queryCity"
                placeholder="请输入到达城市"
                class="full-width"
              ></el-autocomplete>
            </el-form-item>
          </el-col>

          <!-- 日期选择 -->
          <el-col :xs="24" :sm="12" :md="8" :lg="8">
            <el-form-item label="出发日期">
              <el-date-picker
                v-model="searchForm.departureDate"
                type="date"
                placeholder="选择出发日期"
                class="full-width"
                :disabled-date="disablePastDates"
              ></el-date-picker>
            </el-form-item>
          </el-col>

          <el-col :xs="24" :sm="12" :md="8" :lg="8" v-if="searchForm.tripType === 'roundTrip'">
            <el-form-item label="返程日期">
              <el-date-picker
                v-model="searchForm.returnDate"
                type="date"
                placeholder="选择返程日期"
                class="full-width"
                :disabled-date="disableInvalidReturnDates"
              ></el-date-picker>
            </el-form-item>
          </el-col>

          <!-- 乘客信息 -->
          <el-col :xs="24" :sm="12" :md="8" :lg="8">
            <el-form-item label="乘客">
              <el-select v-model="searchForm.passengers" placeholder="选择乘客数量" class="full-width">
                <el-option
                  v-for="i in 10"
                  :key="i"
                  :label="`${i} 位乘客`"
                  :value="i"
                ></el-option>
              </el-select>
            </el-form-item>
          </el-col>

          <!-- 舱位等级 -->
          <el-col :xs="24" :sm="12" :md="8" :lg="8">
            <el-form-item label="舱位等级">
              <el-select v-model="searchForm.cabinClass" placeholder="选择舱位等级" class="full-width">
                <el-option label="经济舱" value="economy"></el-option>
                <el-option label="高端经济舱" value="premiumEconomy"></el-option>
                <el-option label="商务舱" value="business"></el-option>
                <el-option label="头等舱" value="first"></el-option>
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <!-- 搜索按钮 -->
        <div class="search-button-container">
          <el-button type="primary" @click="searchFlights" :loading="loading" class="search-button">
            搜索航班
          </el-button>
        </div>
      </el-form>
    </div>

    <!-- 搜索结果 -->
    <div v-if="showResults" class="search-results">
      <h2 class="results-title">航班搜索结果</h2>

      <div v-if="loading" class="loading-container">
        <el-skeleton :rows="5" animated />
      </div>

      <div v-else-if="flights.length === 0" class="no-results">
        <el-empty description="没有找到符合条件的航班"></el-empty>
      </div>

      <div v-else class="flight-list">
        <!-- 去程航班 -->
        <div class="flight-direction">
          <h3>{{ searchForm.departureCity }} → {{ searchForm.arrivalCity }}</h3>
          <p class="flight-date">{{ formatDate(searchForm.departureDate) }}</p>
        </div>

        <el-card v-for="(flight, index) in flights" :key="index" class="flight-card">
          <div class="flight-info">
            <div class="airline-info">
              <img :src="getAirlineLogo(flight.airline)" alt="航空公司Logo" class="airline-logo">
              <div>
                <div class="airline-name">{{ flight.airline }}</div>
                <div class="flight-number">{{ flight.flightNumber }}</div>
              </div>
            </div>

            <div class="time-info">
              <div class="departure">
                <div class="time">{{ flight.departureTime }}</div>
                <div class="airport">{{ flight.departureAirport }}</div>
              </div>

              <div class="flight-duration">
                <div class="duration-line"></div>
                <div class="duration-text">{{ flight.duration }}</div>
              </div>

              <div class="arrival">
                <div class="time">{{ flight.arrivalTime }}</div>
                <div class="airport">{{ flight.arrivalAirport }}</div>
              </div>
            </div>

            <div class="price-info">
              <div class="price">¥{{ flight.price }}</div>
              <el-button type="primary" size="small" @click="bookFlight(flight)">预订</el-button>
            </div>
          </div>
        </el-card>

        <!-- 返程航班 -->
        <div v-if="searchForm.tripType === 'roundTrip' && returnFlights.length > 0" class="return-flights">
          <div class="flight-direction">
            <h3>{{ searchForm.arrivalCity }} → {{ searchForm.departureCity }}</h3>
            <p class="flight-date">{{ formatDate(searchForm.returnDate) }}</p>
          </div>

          <el-card v-for="(flight, index) in returnFlights" :key="`return-${index}`" class="flight-card">
            <div class="flight-info">
              <div class="airline-info">
                <img :src="getAirlineLogo(flight.airline)" alt="航空公司Logo" class="airline-logo">
                <div>
                  <div class="airline-name">{{ flight.airline }}</div>
                  <div class="flight-number">{{ flight.flightNumber }}</div>
                </div>
              </div>

              <div class="time-info">
                <div class="departure">
                  <div class="time">{{ flight.departureTime }}</div>
                  <div class="airport">{{ flight.departureAirport }}</div>
                </div>

                <div class="flight-duration">
                  <div class="duration-line"></div>
                  <div class="duration-text">{{ flight.duration }}</div>
                </div>

                <div class="arrival">
                  <div class="time">{{ flight.arrivalTime }}</div>
                  <div class="airport">{{ flight.arrivalAirport }}</div>
                </div>
              </div>

              <div class="price-info">
                <div class="price">¥{{ flight.price }}</div>
                <el-button type="primary" size="small" @click="bookFlight(flight)">预订</el-button>
              </div>
            </div>
          </el-card>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { ElMessage } from 'element-plus';

// 搜索表单数据
const searchForm = reactive({
  tripType: 'roundTrip',
  departureCity: '',
  arrivalCity: '',
  departureDate: '',
  returnDate: '',
  passengers: 1,
  cabinClass: 'economy'
});

// 状态变量
const loading = ref(false);
const showResults = ref(false);
const flights = ref([]);
const returnFlights = ref([]);

// 完整城市列表（包含机场代码）
const cities = [
  { value: '北京', label: '北京 (PEK/BJS)' },
  { value: '上海', label: '上海 (SHA/PVG)' },
  { value: '广州', label: '广州 (CAN)' },
  { value: '深圳', label: '深圳 (SZX)' },
  { value: '成都', label: '成都 (CTU)' },
  { value: '杭州', label: '杭州 (HGH)' },
  { value: '西安', label: '西安 (XIY)' },
  { value: '重庆', label: '重庆 (CKG)' },
  { value: '南京', label: '南京 (NKG)' },
  { value: '厦门', label: '厦门 (XMN)' },
  { value: '武汉', label: '武汉 (WUH)' },
  { value: '青岛', label: '青岛 (TAO)' }
];

// 完整航空公司列表
const airlines = [
  { name: '中国国际航空', code: 'CA' },
  { name: '东方航空', code: 'MU' },
  { name: '南方航空', code: 'CZ' },
  { name: '海南航空', code: 'HU' },
  { name: '厦门航空', code: 'MF' },
  { name: '四川航空', code: '3U' },
  { name: '深圳航空', code: 'ZH' },
  { name: '山东航空', code: 'SC' },
  { name: '吉祥航空', code: 'HO' },
  { name: '春秋航空', code: '9C' },
  { name: '首都航空', code: 'JD' },
  { name: '天津航空', code: 'GS' }
];

// 完整固定航班数据
const flightData = {
  // 北京出发
  '北京-上海': [
    { 
      airline: '中国国际航空',
      flightNumber: 'CA1501',
      departureTime: '08:30',
      arrivalTime: '10:45',
      duration: '2小时15分',
      price: 680,
      departureAirport: '北京首都国际机场T3',
      arrivalAirport: '上海虹桥机场T2'
    },
    {
      airline: '东方航空',
      flightNumber: 'MU5102',
      departureTime: '10:00',
      arrivalTime: '12:15',
      duration: '2小时15分',
      price: 650,
      departureAirport: '北京大兴国际机场',
      arrivalAirport: '上海浦东机场T1'
    },
    {
      airline: '南方航空',
      flightNumber: 'CZ6111',
      departureTime: '14:20',
      arrivalTime: '16:35',
      duration: '2小时15分',
      price: 620,
      departureAirport: '北京大兴国际机场',
      arrivalAirport: '上海虹桥机场T2'
    }
  ],
  '上海-北京': [
    {
      airline: '中国国际航空',
      flightNumber: 'CA1855',
      departureTime: '18:00',
      arrivalTime: '20:15',
      duration: '2小时15分',
      price: 710,
      departureAirport: '上海浦东机场T2',
      arrivalAirport: '北京首都国际机场T3'
    },
    {
      airline: '东方航空',
      flightNumber: 'MU5155',
      departureTime: '07:30',
      arrivalTime: '09:45',
      duration: '2小时15分',
      price: 680,
      departureAirport: '上海虹桥机场T2',
      arrivalAirport: '北京大兴国际机场'
    }
  ],
  // 其他航线数据...
};

// 城市搜索建议
const queryCity = (queryString, callback) => {
  const results = queryString
    ? cities.filter(city => city.value.includes(queryString) || city.label.includes(queryString))
    : cities;
  callback(results);
};

// 日期禁用逻辑
const disablePastDates = (date) => {
  return date < new Date(new Date().setHours(0, 0, 0, 0));
};

const disableInvalidReturnDates = (date) => {
  if (!searchForm.departureDate) return disablePastDates(date);
  return date < searchForm.departureDate;
};

// 日期格式化
const formatDate = (date) => {
  if (!date) return '';
  const d = new Date(date);
  const options = { year: 'numeric', month: '2-digit', day: '2-digit', weekday: 'short' };
  return d.toLocaleDateString('zh-CN', options).replace(/\//g, '-');
};

// 获取航空公司Logo
const getAirlineLogo = (airlineName) => {
  const airline = airlines.find(a => a.name === airlineName);
  return airline 
    ? `https://via.placeholder.com/40x40.png?text=${airline.code}`
    : 'https://via.placeholder.com/40x40.png?text=LOGO';
};

// 搜索航班
const searchFlights = () => {
  // 表单验证
  if (!searchForm.departureCity) {
    ElMessage.warning('请输入出发城市');
    return;
  }
  if (!searchForm.arrivalCity) {
    ElMessage.warning('请输入到达城市');
    return;
  }
  if (searchForm.departureCity === searchForm.arrivalCity) {
    ElMessage.error('始发地和目的地不能相同');
    return;
  }
  if (!searchForm.departureDate) {
    ElMessage.warning('请选择出发日期');
    return;
  }
  if (searchForm.tripType === 'roundTrip' && !searchForm.returnDate) {
    ElMessage.warning('请选择返程日期');
    return;
  }

  loading.value = true;
  showResults.value = true;

  // 模拟API请求
  setTimeout(() => {
    const routeKey = `${searchForm.departureCity}-${searchForm.arrivalCity}`;
    flights.value = flightData[routeKey] || [];

    if (searchForm.tripType === 'roundTrip') {
      const returnRouteKey = `${searchForm.arrivalCity}-${searchForm.departureCity}`;
      returnFlights.value = flightData[returnRouteKey] || [];
    } else {
      returnFlights.value = [];
    }

    loading.value = false;
  }, 1500);
};

// 预订航班
const bookFlight = (flight) => {
  ElMessage.success(`已选择 ${flight.airline} ${flight.flightNumber} 航班，即将跳转到预订页面`);
  // 实际跳转逻辑...
};
</script>

<style scoped>
/* 保持原有完整样式不变 */
.flight-booking {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

.page-title {
  font-size: 2rem;
  margin-bottom: 2rem;
  color: #333;
  text-align: center;
  margin-top: -10px;
}

.search-form-container {
  background-color: #f5f7fa;
  border-radius: 8px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

/* ...其余完整样式保持不变... */

.price-info .price {
  font-size: 1.5rem;
  font-weight: bold;
  color: #f56c6c;
  margin-bottom: 0.5rem;
}

@media (max-width: 768px) {
  .flight-info {
    flex-direction: column;
    align-items: flex-start;
  }

  .airline-info, .time-info, .price-info {
    width: 100%;
    margin-bottom: 1rem;
  }

  .time-info {
    order: -1;
  }
}
</style>