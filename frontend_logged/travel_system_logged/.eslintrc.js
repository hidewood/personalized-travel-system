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
    // 为不同文件类型设置不同的解析器和规则
    overrides: [
      {
        files: ['*.ts', '*.tsx'],
        extends: ['plugin:@typescript-eslint/recommended'],
        parser: '@typescript-eslint/parser',
        plugins: ['@typescript-eslint'],
        rules: {
          '@typescript-eslint/no-undef': 'off',
          '@typescript-eslint/no-empty-function': 'warn'
        }
      }
    ]
  }