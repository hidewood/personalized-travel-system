<template>
    <div class="app-container">
      <!-- 导航栏 -->
      <el-header class="header">
        <div class="logo">旅行助手</div>
        <el-menu
          mode="horizontal"
          :default-active="activeMenu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="recommend">景点推荐</el-menu-item>
          <el-menu-item index="route">路线规划</el-menu-item>
          <el-menu-item index="search">场所查询</el-menu-item>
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
          <el-row :gutter="30">
            <el-col :span="6" v-for="feature in features" :key="feature.id">
              <el-card class="feature-card">
                <i :class="feature.icon"></i>
                <h3>{{ feature.title }}</h3>
                <p>{{ feature.description }}</p>
                <el-button type="primary" @click="goTo(feature.route)">立即使用</el-button>
              </el-card>
            </el-col>
          </el-row>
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
      icon: 'el-icon-map-location',
      title: '智能推荐',
      description: '根据偏好推荐最佳景点',
      route: '/recommend'
    },
    {
      id: 2,
      icon: 'el-icon-route',
      title: '路线规划',
      description: '自定义个性化旅行路线',
      route: '/route'
    },
    {
      id: 3,
      icon: 'el-icon-search',
      title: '场所查询',
      description: '实时查询景区开放信息',
      route: '/search'
    },
    {
      id: 4,
      icon: 'el-icon-document',
      title: '游记社区',
      description: '分享你的旅行故事',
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
  
  .feature-card {
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 1.5rem;
    transition: transform 0.3s;
  }
  
  .feature-card:hover {
    transform: translateY(-5px);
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

  /deep/.el-carousel__container {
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
@media (max-width: 768px) {
  .logo-text {
    font-size: 2.4rem;
  }
}

@media (max-width: 480px) {
  .logo-text {
    font-size: 2rem;
  }
}

  /* @media (max-width: 768px) {
  .carousel {
    height: 35vh;
  }
  
  .carousel-title {
    font-size: 1.5rem;
    bottom: 1rem;
  } 
  } */

</style>