import request from '@/utils/request';

/**
 * 获取所有地点
 * @returns {Promise} - 返回所有地点的Promise
 */
export function getAllLocations() {
  return request({
    url: '/api/locations',
    method: 'get'
  });
}

/**
 * 获取地点详情
 * @param {number} locationId - 地点ID
 * @returns {Promise} - 返回地点详情的Promise
 */
export function getLocationDetail(locationId) {
  return request({
    url: `/api/locations/${locationId}`,
    method: 'get'
  });
}

/**
 * 按条件查询地点
 * @param {Object} params - 查询参数
 * @param {string} [params.name] - 地点名称，支持模糊查询
 * @param {number} [params.type] - 地点类型，0: 学校, 1: 景点
 * @param {string} [params.keyword] - 关键词，支持模糊查询
 * @param {number} [params.sortOrder] - 排序方式，0: 按人气排序, 1: 按评分排序
 * @returns {Promise} - 返回查询结果的Promise
 */
export function queryLocations(params) {
  return request({
    url: '/api/locations/query',
    method: 'get',
    params
  });
}

/**
 * 更新地点浏览计数
 * @param {number} locationId - 地点ID
 * @param {Object} data - 请求数据
 * @param {number} data.user_id - 用户ID
 * @returns {Promise} - 返回更新结果的Promise
 */
export function updateLocationBrowseCount(locationId, data) {
  return request({
    url: `/api/locations/browse/${locationId}`,
    method: 'post',
    data
  });
}

/**
 * 搜索地点
 * @param {Object} params - 搜索参数
 * @param {string} params.keyword - 搜索关键词
 * @returns {Promise} - 返回搜索结果的Promise
 */
export function searchLocations(params) {
  return request({
    url: '/api/locations/search',
    method: 'get',
    params
  });
}
