import axios from './axios';

// 注册
export const register = async (userData) => {
  try {
    const response = await axios.post('/auth/register', userData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || '注册失败');
  }
};

// 登录
export const login = async (credentials) => {
  try {
    const response = await axios.post('/auth/login', credentials);
    if (response.data.status === 'success') {
      // 存储token
      localStorage.setItem('authToken', response.data.access_token);
      localStorage.setItem('refreshToken', response.data.refresh_token);
      return response.data.user;
    } else {
      throw new Error(response.data.message || '登录失败');
    }
  } catch (error) {
    throw new Error(error.response?.data?.message || '登录失败');
  }
};

// 获取当前用户信息
export const getCurrentUser = async () => {
  try {
    const response = await axios.get('/auth/me');
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || '获取用户信息失败');
  }
};

// 登出
export const logout = async () => {
  try {
    await axios.post('/auth/logout');
    localStorage.removeItem('authToken');
    localStorage.removeItem('refreshToken');
  } catch (error) {
    console.error('登出时发生错误:', error);
  }
};

// 刷新token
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