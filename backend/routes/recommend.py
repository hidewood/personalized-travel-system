from flask import Blueprint, request, jsonify
from models.location import Location
from models.user import User
from utils.database import db
from utils.response import success, error
from sqlalchemy import func, desc
import numpy as np
from collections import defaultdict

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/popular', methods=['GET'])
def get_popular_locations():
    """
    获取热门地点推荐
    根据地点的人气（popularity）排序，返回前10个热门地点
    """
    try:
        # 获取人气最高的10个地点
        popular_locations = Location.query.order_by(
            Location.popularity.desc()
        ).limit(10).all()
        
        # 如果没有找到地点，返回空列表
        if not popular_locations:
            return success({'locations': []}, 'No popular locations found')
        
        # 将地点转换为字典列表
        locations = [location.to_dict() for location in popular_locations]
        
        return success({'locations': locations}, 'Popular locations retrieved successfully')
    except Exception as e:
        return error(f'Error retrieving popular locations: {str(e)}')

@recommend_bp.route('/collaborative', methods=['POST'])
def get_collaborative_recommendations():
    """
    基于协同过滤的地点推荐
    根据用户的浏览历史，推荐其他用户也浏览过的地点
    """
    try:
        data = request.get_json()
        
        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')
        
        user_id = data['user_id']
        
        # 检查用户是否存在
        user = User.query.get(user_id)
        if not user:
            return error('User not found')
        
        # 获取用户浏览过的地点
        # 假设有一个 LocationBrowse 模型记录用户浏览历史
        # 这里使用原生 SQL 查询示例
        browse_history = db.session.execute(
            """
            SELECT location_id, COUNT(*) as count 
            FROM location_browse_history 
            WHERE user_id = :user_id 
            GROUP BY location_id
            """, 
            {'user_id': user_id}
        ).fetchall()
        
        # 如果用户没有浏览历史，返回热门地点
        if not browse_history:
            return get_popular_locations()
        
        # 获取与当前用户有相似浏览历史的用户
        similar_users = db.session.execute(
            """
            SELECT DISTINCT user_id 
            FROM location_browse_history 
            WHERE location_id IN (
                SELECT location_id 
                FROM location_browse_history 
                WHERE user_id = :user_id
            ) AND user_id != :user_id
            """, 
            {'user_id': user_id}
        ).fetchall()
        
        # 如果没有相似用户，返回热门地点
        if not similar_users:
            return get_popular_locations()
        
        # 获取相似用户浏览过，但当前用户没有浏览过的地点
        similar_user_ids = [user[0] for user in similar_users]
        recommended_locations = db.session.execute(
            """
            SELECT l.*, COUNT(lbh.user_id) as browse_count
            FROM locations l
            JOIN location_browse_history lbh ON l.location_id = lbh.location_id
            WHERE lbh.user_id IN :similar_users
            AND l.location_id NOT IN (
                SELECT location_id 
                FROM location_browse_history 
                WHERE user_id = :user_id
            )
            GROUP BY l.location_id
            ORDER BY browse_count DESC
            LIMIT 10
            """, 
            {'similar_users': tuple(similar_user_ids), 'user_id': user_id}
        ).fetchall()
        
        # 如果没有推荐地点，返回热门地点
        if not recommended_locations:
            return get_popular_locations()
        
        # 将地点转换为字典列表
        locations = []
        for location in recommended_locations:
            location_dict = {
                'location_id': location[0],
                'name': location[1],
                'type': location[2],
                'keyword': location[3],
                'popularity': location[4],
                'evaluation': location[5],
                'browse_count': location[6]
            }
            locations.append(location_dict)
        
        return success({'locations': locations}, 'Collaborative recommendations retrieved successfully')
    except Exception as e:
        return error(f'Error retrieving collaborative recommendations: {str(e)}')

@recommend_bp.route('/content', methods=['POST'])
def get_content_recommendations():
    """
    基于内容的地点推荐
    根据地点的关键词和类型，推荐相似的地点
    """
    try:
        data = request.get_json()
        
        if not data or 'location_id' not in data:
            return error('Missing location_id parameter')
        
        location_id = data['location_id']
        
        # 获取指定地点
        location = Location.query.get(location_id)
        if not location:
            return error('Location not found')
        
        # 获取关键词和类型
        keywords = location.keyword.split(',') if location.keyword else []
        location_type = location.type
        
        # 查找具有相似关键词或相同类型的地点
        similar_locations = Location.query.filter(
            (Location.location_id != location_id) &
            (
                (Location.type == location_type) |
                (func.find_in_set(keywords[0], Location.keyword) if keywords else False)
            )
        ).order_by(Location.popularity.desc()).limit(10).all()
        
        # 如果没有找到相似地点，返回热门地点
        if not similar_locations:
            return get_popular_locations()
        
        # 将地点转换为字典列表
        locations = [location.to_dict() for location in similar_locations]
        
        return success({'locations': locations}, 'Content-based recommendations retrieved successfully')
    except Exception as e:
        return error(f'Error retrieving content-based recommendations: {str(e)}')
