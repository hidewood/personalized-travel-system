const { defineConfig } = require('@vue/cli-service')
// module.exports = defineConfig({
//   transpileDependencies: true
// })

module.exports = {
  devServer: {
    client: {
      overlay: false // 关闭错误覆盖层
    }
  }
}