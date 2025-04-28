const { defineConfig } = require('@vue/cli-service')
// module.exports = defineConfig({
//   transpileDependencies: true
// })

module.exports = {
  devServer: {
    port: 8080, // 前端开发服务器端口
    client: {
      overlay: false // 关闭错误覆盖层
    },
    proxy: {
      '/api': {
        target: 'http://localhost:5000', // 后端API地址
        changeOrigin: true, // 允许跨域
        ws: true // 允许websocket
      }
    }
  }
}

module.exports = {
  configureWebpack: {
    externals: {
      AMap: 'AMap'
    }
  }
}