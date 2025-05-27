// place-search.ts
Component({
  data: {
    // 页面数据
  },
  pageLifetimes: {
    show() {
      if (typeof this.getTabBar === 'function' && this.getTabBar()) {
        this.getTabBar().setData({
          selected: 1
        });
      }
    }
  },
  methods: {
    // 页面方法
  }
})
