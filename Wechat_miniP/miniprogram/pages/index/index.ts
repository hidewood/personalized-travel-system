// index.ts
// 获取应用实例
const app = getApp<IAppOption>()

Component({
  data: {
    // 轮播图数据
    carouselList: [
      {
        title: '热门景点推荐',
        description: '发现全球热门旅游景点',
      },
      {
        title: '特色路线精选',
        description: '专家推荐的最佳旅行路线',
      },
      {
        title: '最优路径规划',
        description: '智能导航为您规划最佳出行路线',
      }
    ],

    // 功能卡片数据
    features: [
      {
        id: 1,
        icon: '★',
        title: '智能推荐',
        description: '根据您的偏好智能推荐最佳景点',
        route: '/pages/recommend/recommend'
      },
      {
        id: 2,
        icon: '◎',
        title: '路线规划',
        description: '智能算法规划最优旅行路线',
        route: '/pages/route-plan/route-plan'
      },
      {
        id: 3,
        icon: '◉',
        title: '场所查询',
        description: '实时查询景区信息与服务',
        route: '/pages/place-search/place-search'
      },
      {
        id: 4,
        icon: '✈',
        title: '机票预订',
        description: '便捷预订国内外航班',
        route: '/pages/flight-booking/flight-booking'
      },
      {
        id: 5,
        icon: '📔',
        title: '游记社区',
        description: '分享精彩旅行故事',
        route: '/pages/diary/diary'
      },
      {
        id: 6,
        icon: '📞',
        title: '联系我们',
        description: '获取帮助与客户支持',
        route: '/pages/contact/contact'
      }
    ],

    // 热门景点数据
    popularPlaces: [
      {
        id: 1,
        name: '故宫博物院',
        address: '北京市东城区景山前街4号',
        category: 'culture',
        region: '北京',
        rating: 4.8,
        reviews: 1250,
        tags: ['历史', '宫殿', '古迹']
      },
      {
        id: 2,
        name: '外滩观光隧道',
        address: '上海市黄浦区中山东一路',
        category: 'sightseeing',
        region: '上海',
        rating: 4.7,
        reviews: 980,
        tags: ['夜景', '网红打卡', '江景']
      },
      {
        id: 3,
        name: '颐和园',
        address: '北京市海淀区新建宫门路19号',
        category: 'culture',
        region: '北京',
        rating: 4.9,
        reviews: 1560,
        tags: ['园林', '湖景', '历史']
      }
    ]
  },

  pageLifetimes: {
    show() {
      if (typeof this.getTabBar === 'function' && this.getTabBar()) {
        this.getTabBar().setData({
          selected: 0
        });
      }
    }
  },

  methods: {
    // 导航到对应页面
    navigateTo(e: any) {
      const url = e.currentTarget.dataset.url;
      wx.navigateTo({
        url: url
      });
    },

    // 跳转到景点详情
    goToPlaceDetail(e: any) {
      const id = e.currentTarget.dataset.id;
      wx.navigateTo({
        url: `/pages/place-detail/place-detail?id=${id}`
      });
    },

    // 用户点击轮播图
    onCarouselTap(e: any) {
      const index = e.currentTarget.dataset.index;
      const item = this.data.carouselList[index];

      // 根据轮播图内容跳转到不同页面
      if (index === 0) {
        wx.navigateTo({
          url: '/pages/place-search/place-search'
        });
      } else if (index === 1) {
        wx.navigateTo({
          url: '/pages/recommend/recommend'
        });
      } else if (index === 2) {
        wx.navigateTo({
          url: '/pages/route-plan/route-plan'
        });
      }
    }
  }
})
