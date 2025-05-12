"""
Recommendation routes (redirects to advanced recommendation routes)
This module provides backward compatibility for old recommendation routes
"""

from flask import Blueprint, request
from utils.response import error

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/popular', methods=['GET'])
@recommend_bp.route('/popularity', methods=['GET'])
def get_popular_locations():
    """
    获取热门地点推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_popular_locations as advanced_popular
    return advanced_popular()

@recommend_bp.route('/rating', methods=['GET'])
def get_top_rated_locations():
    """
    获取评分最高的地点推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_top_rated_locations as advanced_rating
    return advanced_rating()

@recommend_bp.route('/collaborative', methods=['POST'])
def get_collaborative_recommendations():
    """
    基于协同过滤的地点推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_collaborative_recommendations as advanced_collaborative
    return advanced_collaborative()

@recommend_bp.route('/all-locations', methods=['POST'])
def get_all_locations_with_collaborative():
    """
    获取所有地点，但按照协同过滤进行排序 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_all_locations_with_collaborative as advanced_all_locations
    return advanced_all_locations()

@recommend_bp.route('/content', methods=['POST'])
def get_content_recommendations():
    """
    基于内容的地点推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_content_recommendations as advanced_content
    return advanced_content()

@recommend_bp.route('/hybrid', methods=['POST'])
def get_hybrid_recommendations():
    """
    混合推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_hybrid_recommendations as advanced_hybrid
    return advanced_hybrid()

# 文章推荐相关路由

@recommend_bp.route('/articles/popular', methods=['GET'])
def get_popular_articles():
    """
    获取热门文章推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_popular_articles as advanced_popular_articles
    return advanced_popular_articles()

@recommend_bp.route('/articles/rating', methods=['GET'])
def get_top_rated_articles():
    """
    获取评分最高的文章推荐 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_top_rated_articles as advanced_top_rated_articles
    return advanced_top_rated_articles()

@recommend_bp.route('/articles/all', methods=['POST'])
def get_all_articles_with_collaborative():
    """
    获取所有文章，但按照协同过滤进行排序 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_all_articles_with_collaborative as advanced_all_articles
    return advanced_all_articles()

@recommend_bp.route('/similar_users', methods=['POST'])
def get_similar_users():
    """
    获取与指定用户相似的用户列表 (重定向到高级推荐系统)
    """
    # 重定向到高级推荐系统
    from routes.advanced_recommend import get_similar_users as advanced_similar_users
    return advanced_similar_users()
