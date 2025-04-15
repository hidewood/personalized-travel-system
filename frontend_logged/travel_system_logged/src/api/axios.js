import axios from 'axios';

// 创建axios实例
const instance = axios.create({
  baseURL: process.env.VUE_APP_API_URL || '/api', // 默认使用代理配置的/api
  timeout: 15000, // 请求超时时间
  headers: {
    'Content-Type': 'application/json'
  }
});

// 请求拦截器
instance.interceptors.request.use(
  config => {
    // 从localStorage获取token
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
  },
  error => {
    return Promise.reject(error);
  }
);

// 响应拦截器
instance.interceptors.response.use(
  response => {
    return response;
  },
  error => {
    if (error.response) {
      switch (error.response.status) {
        case 401: // 未授权
          // 清除token并跳转到登录页
          localStorage.removeItem('authToken');
          window.location.href = '/login';
          break;
        case 403: // 权限不足
          console.error('权限不足');
          break;
        case 404: // 请求不存在
          console.error('请求的资源不存在');
          break;
        case 500: // 服务器错误
          console.error('服务器错误');
          break;
        default:
          console.error('其他错误');
      }
    }
    return Promise.reject(error);
  }
);

export default instance; 