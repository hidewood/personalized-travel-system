import request from '@/utils/request';

/**
 * 获取美食推荐列表
 * @param {Object} params - 请求参数
 * @param {number} [params.limit=10] - 返回结果数量限制
 * @param {string} [params.cuisine_type] - 菜系类型
 * @param {number} [params.location_id] - 关联的地点ID
 * @returns {Promise} - 返回美食推荐列表的Promise
 */
export function getFoodRecommendations(params) {
  return request({
    url: '/api/food/recommendations',
    method: 'get',
    params
  });
}

/**
 * 获取热门美食
 * @param {Object} params - 请求参数
 * @param {number} [params.limit=10] - 返回结果数量限制
 * @returns {Promise} - 返回热门美食的Promise
 */
export function getPopularFood(params) {
  return request({
    url: '/api/food/popular',
    method: 'get',
    params
  });
}

/**
 * 获取特色美食
 * @param {Object} params - 请求参数
 * @param {number} [params.limit=10] - 返回结果数量限制
 * @param {string} [params.region] - 地区
 * @returns {Promise} - 返回特色美食的Promise
 */
export function getSpecialFood(params) {
  return request({
    url: '/api/food/special',
    method: 'get',
    params
  });
}

/**
 * 获取美食详情
 * @param {number} foodId - 美食ID
 * @returns {Promise} - 返回美食详情的Promise
 */
export function getFoodDetail(foodId) {
  return request({
    url: `/api/food/${foodId}`,
    method: 'get'
  });
}

/**
 * 搜索美食
 * @param {Object} params - 搜索参数
 * @param {string} params.keyword - 搜索关键词
 * @param {string} [params.cuisine_type] - 菜系类型
 * @param {string} [params.region] - 地区
 * @returns {Promise} - 返回搜索结果的Promise
 */
export function searchFood(params) {
  return request({
    url: '/api/food/search',
    method: 'get',
    params
  });
}

/**
 * 获取美食评分
 * @param {number} foodId - 美食ID
 * @returns {Promise} - 返回美食评分的Promise
 */
export function getFoodRating(foodId) {
  return request({
    url: `/api/food/${foodId}/rating`,
    method: 'get'
  });
}

/**
 * 对美食进行评分
 * @param {Object} data - 评分数据
 * @param {number} data.food_id - 美食ID
 * @param {number} data.user_id - 用户ID
 * @param {number} data.rating - 评分（1-5）
 * @returns {Promise} - 返回评分结果的Promise
 */
export function rateFood(data) {
  return request({
    url: '/api/food/rate',
    method: 'post',
    data
  });
}

/**
 * 获取用户对美食的评分
 * @param {number} userId - 用户ID
 * @param {number} foodId - 美食ID
 * @returns {Promise} - 返回用户评分的Promise
 */
export function getUserFoodRating(userId, foodId) {
  return request({
    url: `/api/food/user/${userId}/food/${foodId}`,
    method: 'get'
  });
}

/**
 * 收藏美食
 * @param {Object} data - 收藏数据
 * @param {number} data.food_id - 美食ID
 * @param {number} data.user_id - 用户ID
 * @returns {Promise} - 返回收藏结果的Promise
 */
export function favoriteFood(data) {
  return request({
    url: '/api/food/favorite',
    method: 'post',
    data
  });
}

/**
 * 取消收藏美食
 * @param {Object} data - 取消收藏数据
 * @param {number} data.food_id - 美食ID
 * @param {number} data.user_id - 用户ID
 * @returns {Promise} - 返回取消收藏结果的Promise
 */
export function unfavoriteFood(data) {
  return request({
    url: '/api/food/unfavorite',
    method: 'post',
    data
  });
}

/**
 * 检查美食是否已收藏
 * @param {Object} data - 检查数据
 * @param {number} data.food_id - 美食ID
 * @param {number} data.user_id - 用户ID
 * @returns {Promise} - 返回检查结果的Promise
 */
export function checkFoodFavorite(data) {
  return request({
    url: '/api/food/favorite/check',
    method: 'post',
    data
  });
}

/**
 * 获取用户收藏的所有美食
 * @param {number} userId - 用户ID
 * @returns {Promise} - 返回用户收藏美食的Promise
 */
export function getUserFoodFavorites(userId) {
  return request({
    url: `/api/food/favorite/user/${userId}`,
    method: 'get'
  });
}
