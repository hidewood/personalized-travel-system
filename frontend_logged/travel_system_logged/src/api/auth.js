import axios from './axios';
// 测试连接
export const testConnection = async () => {
  try {
    const response = await axios.get('/test');
    console.log('测试连接响应:', response.data);
    return response.data;
  } catch (error) {
   // console.error('测试连接失败:', error);
   console.error('测试连接失败:')
   console.error('➡️ message:', error.message)
   console.error('➡️ config:', error.config)
   console.error('➡️ response:', error.response)
   console.error('➡️ request:', error.request)

    throw error;
  }
};

// 注册
export const register = async (userData) => {
  try {
    console.log('发送注册请求:', userData);
    const response = await axios.post('/auth/register', userData);
    console.log('注册响应:', response.data);

    if (response.data.status === 'success') {
      console.log("响应了")
      return {
        status: 'success',
        user: response.data.user,
        token: response.data.token
      };
    } else {
      throw new Error(response.data.error || '注册失败');
    }
  } catch (error) {
    console.error('注册错误:', error);
    throw error;
  }
};

// 登录
export const login = async (credentials) => {
  try {
    console.log('发送登录请求:', credentials);
    const response = await axios.post('/auth/login', credentials);
    console.log('登录响应:', response.data);

    // 适配Flask后端的响应格式
    if (response.data.code === 0) {
      return {
        status: 'success',
        user: response.data.data.user,
        token: response.data.data.token
      };
    } else {
      throw new Error(response.data.message || '登录失败');
    }
  } catch (error) {
    console.error('登录错误:', error);
    if (error.response && error.response.data) {
      throw new Error(error.response.data.message || '登录失败');
    }
    throw error;
  }
};

// 获取当前用户信息______________________________________________________________新加的
export const getCurrentUser = async () => {
  try {
    const response = await axios.get('/auth/me');
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.error || '获取用户信息失败');
  }
};
// 登出——————————————————————————————————————————新增
export const logout = async () => {
  try {
    await axios.post('/auth/logout');
    localStorage.removeItem('authToken');
    localStorage.clear();
  } catch (error) {
    console.error('登出时发生错误:', error);
  }
};
// 刷新token——————————————————————————————————————————————————————新
export const refreshToken = async () => {
  try {
    const refreshToken = localStorage.getItem('refreshToken');
    if (!refreshToken) {
      throw new Error('No refresh token available');
    }
    const response = await axios.post('/auth/refresh', {}, {
      headers: {
        'Authorization': `Bearer ${refreshToken}`
      }
    });
    if (response.data.status === 'success') {
      localStorage.setItem('authToken', response.data.access_token);
      return response.data.access_token;
    }
  } catch (error) {
    throw new Error(error.response?.data?.message || '刷新token失败');
  }
};