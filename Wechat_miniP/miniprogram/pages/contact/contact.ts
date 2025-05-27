// contact.ts
Component({
  data: {
    // 页面数据
  },
  methods: {
    // 提交反馈
    submitFeedback() {
      wx.showToast({
        title: '反馈已提交',
        icon: 'success',
        duration: 2000
      });
    }
  }
})
