"""
餐馆用户交互路由模块

该模块提供餐馆用户交互的API接口，包括：
1. 收藏餐馆
2. 取消收藏餐馆
3. 检查是否已收藏餐馆
4. 获取用户收藏的餐馆列表
5. 评论餐馆
6. 获取餐馆评论列表
"""

from flask import Blueprint, request, current_app
from models.restaurant import Restaurant
from models.restaurant_favorite import RestaurantFavorite
from models.restaurant_comment import RestaurantComment
from utils.database import db
from utils.response import success, error
from sqlalchemy import desc

restaurant_user_bp = Blueprint('restaurant_user', __name__)


@restaurant_user_bp.route('/favorite', methods=['POST'])
def favorite_restaurant():
    """
    收藏餐馆
    """
    try:
        # 获取请求参数
        data = request.get_json()
        user_id = data.get('user_id')
        restaurant_id = data.get('restaurant_id')

        # 检查参数
        if not user_id or not restaurant_id:
            return error("缺少必要参数")

        # 检查餐馆是否存在
        restaurant = Restaurant.query.get(restaurant_id)
        if not restaurant:
            return error("餐馆不存在")

        # 检查是否已收藏
        favorite = RestaurantFavorite.query.filter_by(
            user_id=user_id,
            restaurant_id=restaurant_id
        ).first()

        if favorite:
            return error("已收藏该餐馆")

        # 创建收藏记录
        favorite = RestaurantFavorite(
            user_id=user_id,
            restaurant_id=restaurant_id
        )
        db.session.add(favorite)
        db.session.commit()

        return success(favorite.to_dict())
    except Exception as e:
        current_app.logger.error(f"收藏餐馆出错: {str(e)}")
        return error(str(e))


@restaurant_user_bp.route('/unfavorite', methods=['POST'])
def unfavorite_restaurant():
    """
    取消收藏餐馆
    """
    try:
        # 获取请求参数
        data = request.get_json()
        user_id = data.get('user_id')
        restaurant_id = data.get('restaurant_id')

        # 检查参数
        if not user_id or not restaurant_id:
            return error("缺少必要参数")

        # 查询收藏记录
        favorite = RestaurantFavorite.query.filter_by(
            user_id=user_id,
            restaurant_id=restaurant_id
        ).first()

        if not favorite:
            return error("未收藏该餐馆")

        # 删除收藏记录
        db.session.delete(favorite)
        db.session.commit()

        return success({"message": "取消收藏成功"})
    except Exception as e:
        current_app.logger.error(f"取消收藏餐馆出错: {str(e)}")
        return error(str(e))


@restaurant_user_bp.route('/favorite/check', methods=['POST'])
def check_favorite():
    """
    检查是否已收藏餐馆
    """
    try:
        # 获取请求参数
        data = request.get_json()
        user_id = data.get('user_id')
        restaurant_id = data.get('restaurant_id')

        # 检查参数
        if not user_id or not restaurant_id:
            return error("缺少必要参数")

        # 查询收藏记录
        favorite = RestaurantFavorite.query.filter_by(
            user_id=user_id,
            restaurant_id=restaurant_id
        ).first()

        return success({"is_favorite": favorite is not None})
    except Exception as e:
        current_app.logger.error(f"检查收藏状态出错: {str(e)}")
        return error(str(e))


@restaurant_user_bp.route('/favorite/user/<int:user_id>', methods=['GET'])
def get_user_favorites(user_id):
    """
    获取用户收藏的餐馆列表
    """
    try:
        # 查询用户收藏的餐馆
        favorites = RestaurantFavorite.query.filter_by(user_id=user_id).all()
        
        # 获取餐馆详情
        result = []
        for favorite in favorites:
            restaurant = Restaurant.query.get(favorite.restaurant_id)
            if restaurant:
                restaurant_dict = restaurant.to_dict()
                restaurant_dict['favorite_id'] = favorite.id
                restaurant_dict['favorite_time'] = favorite.created_at.strftime('%Y-%m-%d %H:%M:%S') if favorite.created_at else None
                result.append(restaurant_dict)
        
        return success(result)
    except Exception as e:
        current_app.logger.error(f"获取用户收藏餐馆出错: {str(e)}")
        return error(str(e))


@restaurant_user_bp.route('/comment', methods=['POST'])
def comment_restaurant():
    """
    评论餐馆
    """
    try:
        # 获取请求参数
        data = request.get_json()
        user_id = data.get('user_id')
        restaurant_id = data.get('restaurant_id')
        content = data.get('content')
        rating = data.get('rating')

        # 检查参数
        if not user_id or not restaurant_id or not content or rating is None:
            return error("缺少必要参数")

        # 检查餐馆是否存在
        restaurant = Restaurant.query.get(restaurant_id)
        if not restaurant:
            return error("餐馆不存在")

        # 创建评论记录
        comment = RestaurantComment(
            user_id=user_id,
            restaurant_id=restaurant_id,
            content=content,
            rating=rating
        )
        db.session.add(comment)
        
        # 更新餐馆评分
        comments = RestaurantComment.query.filter_by(restaurant_id=restaurant_id).all()
        total_rating = sum([c.rating for c in comments]) + rating
        avg_rating = total_rating / (len(comments) + 1)
        restaurant.evaluation = avg_rating
        
        db.session.commit()

        return success(comment.to_dict())
    except Exception as e:
        current_app.logger.error(f"评论餐馆出错: {str(e)}")
        return error(str(e))


@restaurant_user_bp.route('/comment/<int:restaurant_id>', methods=['GET'])
def get_restaurant_comments(restaurant_id):
    """
    获取餐馆评论列表
    """
    try:
        # 获取请求参数
        limit = request.args.get('limit', 10, type=int)
        
        # 查询餐馆评论
        comments = RestaurantComment.query.filter_by(restaurant_id=restaurant_id)\
            .order_by(desc(RestaurantComment.created_at))\
            .limit(limit)\
            .all()
        
        # 转换为字典列表
        result = [comment.to_dict() for comment in comments]
        
        return success(result)
    except Exception as e:
        current_app.logger.error(f"获取餐馆评论出错: {str(e)}")
        return error(str(e))
