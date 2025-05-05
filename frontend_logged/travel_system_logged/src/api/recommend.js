import request from '@/utils/request'; // 假设你有一个封装好的请求工具

// 获取热度推荐
export function getPopularRecommendations(params) {
  // params 可以包含 limit, type 等
  return request({
    url: '/api/recommend/popularity',
    method: 'get',
    params
  });
}

// 获取混合推荐 (需要用户ID)
export function getHybridRecommendations(data) {
  // data 包含 user_id, limit, weights
  return request({
    url: '/api/recommend/hybrid',
    method: 'post',
    data
  });
}

// 你可以根据需要添加其他接口的函数...