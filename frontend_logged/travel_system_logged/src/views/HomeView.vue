<template>
    <div class="app-container">
      <!-- 导航栏 -->
      <el-header class="header">
        <div class="logo">鸿雁智游</div>
        <el-menu
          mode="horizontal"
          :default-active="activeMenu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="recommend">景点推荐</el-menu-item>
          <el-menu-item index="route">路线规划</el-menu-item>
          <el-menu-item index="search">场所查询</el-menu-item>
          <el-menu-item index="flight">机票预订</el-menu-item>
          <el-menu-item index="diary">游记社区</el-menu-item>
        </el-menu>
      </el-header>

       <!-- 主体内容 -->

      <main class="main-content">

        <!-- 轮播图区域 -->
     <div class="carousel">
          <el-carousel :interval="5000" arrow="always">
            <el-carousel-item v-for="(item, index) in carouselList" :key="index">
              <img :src="item.img" :alt="item.title" class="carousel-img" />
              <h3 class="carousel-title">{{ item.title }}</h3>
            </el-carousel-item>
          </el-carousel>
        </div>

        <!-- 功能卡片区域 -->
        <div class="features">
          <h2 class="section-title">我们的服务</h2>
          <div class="feature-cards-container">
            <el-card class="feature-card" v-for="feature in features" :key="feature.id">
              <div class="icon-container">
                <i :class="feature.icon"></i>
              </div>
              <h3>{{ feature.title }}</h3>
              <p>{{ feature.description }}</p>
              <el-button type="primary" @click="goTo(feature.route)">
                立即使用
                <i class="el-icon-arrow-right"></i>
              </el-button>
            </el-card>
          </div>
        </div>
      </main>

      <!-- 底部信息 -->
      <footer class="footer">
        <!-- <p>© 2024 旅行助手. 保留所有权利</p> -->
      </footer>
    </div>
  </template>

  <script setup>
  import { ref } from 'vue';
  import { useRouter } from 'vue-router';

  const router = useRouter();

  const activeMenu = ref('recommend');

  const carouselList = ref([
    {
      title: '热门景点推荐',
      description: '发现全球热门旅游景点',
      img: require('@/assets/forbidden_city.jpg'),
    },
    {
      img: require('@/assets/special_route.jpg'),
      title: '特色路线精选',
      description: '专家推荐的最佳旅行路线'
    },
    {
      img: require('@/assets/map_example.jpg'),
      title: '最优路径规划',
      description: '智能导航为您规划最佳出行路线'
    }
  ]);

  const features = ref([
    {
      id: 1,
      icon: 'el-icon-star-on',
      title: '智能推荐',
      description: '根据您的偏好智能推荐最佳景点和旅行体验',
      route: '/recommend'
    },
    {
      id: 2,
      icon: 'el-icon-map-location',
      title: '路线规划',
      description: '智能算法规划最优旅行路线，节省时间与精力',
      route: '/route'
    },
    {
      id: 3,
      icon: 'el-icon-position',
      title: '场所查询',
      description: '实时查询景区开放信息、设施与周边服务',
      route: '/search'
    },
    {
      id: 4,
      icon: 'el-icon-tickets',
      title: '机票预订',
      description: '便捷预订国内外航班，享受专属优惠价格',
      route: '/flight'
    },
    {
      id: 5,
      icon: 'el-icon-notebook-2',
      title: '游记社区',
      description: '分享精彩旅行故事，获取真实旅行体验',
      route: '/diary'
    }
  ]);

  const handleMenuSelect = (key) => {
    switch(key) {
      case 'recommend':
        router.push('/recommend');
        break;
      case 'route':
        router.push('/route');
        break;
      case 'search':
        router.push('/search');
        break;
      case 'flight':
        router.push('/flight');
        break;
      case 'diary':
        router.push('/diary');
        break;
    }
  };

  const goTo = (route) => {
    router.push(route);
  };
  </script>

  <style scoped>
   .app-container {
    min-height: 100vh;
  }

  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 2rem;
    background-color: #f5f7fa;
    box-shadow: 0 2px 12px rgba(0,0,0,0.1);
  }

  .features {
    margin-top: 3rem;
    padding: 2rem;
    max-width: 1500px;
    margin-left: auto;
    margin-right: auto;
    position: relative;
    background-color: rgba(245, 247, 250, 0.5);
    border-radius: 16px;
    overflow: hidden;
  }

  .features::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: url('@/assets/map_example.jpg') no-repeat center center;
    background-size: cover;
    opacity: 0.05;
    filter: blur(8px);
    z-index: 0;
  }

  .feature-cards-container {
    display: flex;
    flex-wrap: nowrap;
    justify-content: space-between;
    gap: 20px;
    overflow-x: auto;
    padding-bottom: 15px; /* 为滚动条留出空间 */
    padding-top: 10px;
    scrollbar-width: thin;
    scrollbar-color: #ddd transparent;
  }

  .feature-cards-container::-webkit-scrollbar {
    height: 6px;
  }

  .feature-cards-container::-webkit-scrollbar-track {
    background: transparent;
  }

  .feature-cards-container::-webkit-scrollbar-thumb {
    background-color: #ddd;
    border-radius: 10px;
  }

  .section-title {
    text-align: center;
    font-size: 2.2rem;
    margin-bottom: 2rem;
    color: #333;
    position: relative;
    z-index: 1;
    font-weight: 600;
    text-shadow: 0 1px 2px rgba(255, 255, 255, 0.8);
  }

  .section-title:after {
    content: '';
    display: block;
    width: 80px;
    height: 4px;
    background: linear-gradient(90deg, #409EFF, #64B5F6);
    margin: 0.8rem auto 2.5rem;
    border-radius: 2px;
  }

  .feature-card {
    flex: 1;
    min-width: 200px;
    max-width: 280px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 2rem;
    transition: all 0.3s ease;
    margin-bottom: 1.5rem;
    border-radius: 12px;
    border: none;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
    position: relative;
    overflow: hidden;
    background-color: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
  }

  .feature-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(64, 158, 255, 0.1) 0%, rgba(255, 255, 255, 0) 60%);
    z-index: 0;
  }

  .feature-card::after {
    content: '';
    position: absolute;
    bottom: 0;
    right: 0;
    width: 100%;
    height: 30%;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0) 0%, rgba(64, 158, 255, 0.08) 100%);
    z-index: 0;
  }

  .feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 15px 30px rgba(0,0,0,0.15);
    background-color: rgba(255, 255, 255, 0.95);
  }

  .feature-card > * {
    position: relative;
    z-index: 1;
  }

  .icon-container {
    width: 80px;
    height: 80px;
    margin: 0 auto 1.5rem;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    background: linear-gradient(135deg, rgba(64, 158, 255, 0.1) 0%, rgba(100, 181, 246, 0.1) 100%);
    position: relative;
    box-shadow: 0 4px 15px rgba(64, 158, 255, 0.1);
  }

  .icon-container::before {
    content: '';
    position: absolute;
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.8);
    z-index: 0;
    backdrop-filter: blur(5px);
    -webkit-backdrop-filter: blur(5px);
  }

  .feature-card:hover .icon-container {
    transform: scale(1.05);
    box-shadow: 0 6px 20px rgba(64, 158, 255, 0.2);
  }

  .feature-card i {
    font-size: 2.8rem;
    color: #409EFF;
    position: relative;
    z-index: 1;
    background: linear-gradient(135deg, #409EFF, #64B5F6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }

  .feature-card .el-button i {
    font-size: 1rem;
    margin-left: 5px;
    background: none;
    -webkit-text-fill-color: inherit;
    vertical-align: middle;
  }

  .feature-card h3 {
    font-size: 1.5rem;
    margin-bottom: 1rem;
    color: #333;
    text-align: center;
    font-weight: 600;
  }

  .feature-card p {
    color: #666;
    margin-bottom: 1.8rem;
    flex-grow: 1;
    font-size: 1rem;
    line-height: 1.6;
    text-align: center;
  }

  .feature-card .el-button {
    width: auto;
    padding: 10px 24px;
    font-size: 1rem;
    border-radius: 6px;
    margin: 0 auto;
    display: block;
    position: relative;
    overflow: hidden;
    z-index: 1;
    transition: all 0.3s ease;
  }

  .feature-card .el-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(64, 158, 255, 0.3);
  }

  .footer {
    background-color: #f5f7fa;
    text-align: center;
    padding: 1rem;
    margin-top: 2rem;
  }

  .main-content {
    padding: 2rem 2rem 0;
    position: relative;
    flex:1;
  }

  .carousel {
    height: 50vh !important;
    min-height: 600px !important;
    position: relative;
    overflow: hidden;
    flex:1;
  }

  .carousel-img {
    width: 100%;
    height: 100%;
    object-fit: fill;
  }

  .carousel-title {
    position: absolute;
    bottom: 2rem;
    left: 2rem;
    color: white;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    font-size: 2rem;
    z-index: 10;
  }
  :deep(.el-carousel__container) {
    height: 600px !important;
  }

  .el-carousel__item {
    height: 100% !important;
  }

  .header-logo {
  display: flex;
  align-items: center;
  gap: 1.2rem;
}

.logo {
  font-size: 2rem;        /* 放大字体 */
  font-weight: 800;         /* 加粗文字 */
  color: #000000;           /* 深色文字 */
  letter-spacing: 0.1em;    /* 字母间距 */
  text-transform: uppercase;/* 大写字母 */
}

/* 响应式调整 */
@media (max-width: 1200px) {
  .feature-cards-container {
    justify-content: center;
    flex-wrap: wrap;
  }

  .feature-card {
    min-width: 220px;
    max-width: 300px;
  }
}

@media (max-width: 768px) {
  .logo-text {
    font-size: 2.4rem;
  }

  .feature-card {
    min-width: 200px;
    max-width: 100%;
    margin: 0 10px 20px;
  }
}

@media (max-width: 480px) {
  .logo-text {
    font-size: 2rem;
  }

  .feature-cards-container {
    flex-direction: column;
    align-items: center;
  }

  .feature-card {
    width: 100%;
    max-width: 320px;
  }
}

</style>