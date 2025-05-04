module.exports = {
    globals: {
        AMap: 'readonly', // 声明为只读全局变量
        AMapLoader: 'readonly'
      },
    root: true,
    env: {
      browser: true,
      es2021: true,  // 启用ES2021环境
      node: true
    },
    extends: [
      'eslint:recommended',
      'plugin:vue/vue3-essential'
    ],
    parserOptions: {
      ecmaVersion: 12,
      parser: '@babel/eslint-parser',
      sourceType: 'module'
    },
    plugins: ['vue'],
    rules: {
      // 关闭严格模式检查
      'no-undef': 'off'
    },
    // TypeScript配置已移除
  }