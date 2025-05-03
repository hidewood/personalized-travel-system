from flask import Blueprint, request, jsonify
from models.location import Location, LocationBrowseCount
from models.user import User
from models.location_browse import LocationBrowseHistory
from utils.database import db
from utils.response import success, error
from sqlalchemy import or_

location_bp = Blueprint('location', __name__)

@location_bp.route('', methods=['GET'])
def get_locations():
    """
    Get all locations
    """
    try:
        locations = Location.query.all()
        return jsonify([location.to_dict() for location in locations]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@location_bp.route('/recommend/<int:user_id>', methods=['GET'])
def get_recommend_locations(user_id):
    """
    Get recommended locations for a user
    """
    try:
        # Get browse counts for this user
        browse_counts = LocationBrowseCount.query.filter_by(user_id=user_id).all()

        # Create user view counts dictionary
        user_view_counts = {bc.location_id: bc.count for bc in browse_counts}

        # Get all locations
        all_locations = Location.query.all()

        # If user has browse history, use location-based recommendation
        if user_view_counts:
            from utils.location_based_recommend import location_based_recommend
            recommended_locations = location_based_recommend(user_view_counts, all_locations)

            # Limit to 10 locations
            locations = recommended_locations[:10]
        else:
            # Get locations by popularity if no browse history
            locations = Location.query.order_by(Location.popularity.desc()).limit(10).all()

        return jsonify([location.to_dict() for location in locations]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@location_bp.route('/query', methods=['GET'])
def query_locations():
    """
    Query locations by name, type, and keyword
    Equivalent to Java's LocationController.getQueryLocation()
    """
    try:
        name = request.args.get('name')
        type_val = request.args.get('type')
        keyword = request.args.get('keyword')
        sort_order = request.args.get('sortOrder')

        # Start with all locations
        query = Location.query

        # Apply filters
        if name:
            query = query.filter(Location.name.like(f'%{name}%'))

        if type_val and type_val.isdigit():
            query = query.filter(Location.type == int(type_val))

        if keyword:
            query = query.filter(Location.keyword.like(f'%{keyword}%'))

        # Apply sorting
        if sort_order and sort_order.isdigit():
            sort_order = int(sort_order)
            if sort_order == 0:  # Sort by popularity
                query = query.order_by(Location.popularity.desc())
            elif sort_order == 1:  # Sort by evaluation
                query = query.order_by(Location.evaluation.desc())

        locations = query.all()
        return jsonify([location.to_dict() for location in locations]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@location_bp.route('/browse/<int:location_id>', methods=['POST'])
def update_browse_count(location_id):
    """
    Update browse count for a location
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')

        if not user_id:
            return jsonify({'error': 'Missing user_id parameter'}), 400

        # Check if location exists
        location = Location.query.get(location_id)
        if not location:
            return jsonify({'error': 'Location not found'}), 404

        # Update browse count
        browse_count = LocationBrowseCount.query.filter_by(
            location_id=location_id, user_id=user_id).first()

        if browse_count:
            browse_count.count += 1
        else:
            browse_count = LocationBrowseCount(
                location_id=location_id,
                user_id=user_id,
                count=1
            )
            db.session.add(browse_count)

        # Add browse history record
        browse_history = LocationBrowseHistory(
            user_id=user_id,
            location_id=location_id
        )
        db.session.add(browse_history)

        # Update location popularity
        location.popularity += 1

        db.session.commit()

        return success({}, 'Browse count updated successfully')
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@location_bp.route('/browse/<int:location_id>', methods=['GET'])
def get_browse_count(location_id):
    """
    Get browse count for a location
    """
    try:
        # Sum all browse counts for this location
        total_count = db.session.query(db.func.sum(LocationBrowseCount.count)).filter(
            LocationBrowseCount.location_id == location_id).scalar() or 0

        return jsonify({'count': total_count}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@location_bp.route('/search', methods=['GET'])
def search_locations():
    """
    Search locations by keyword
    """
    try:
        keyword = request.args.get('keyword')
        if not keyword:
            return jsonify({'error': 'Missing keyword parameter'}), 400

        # 搜索包含关键词的地点
        locations = Location.query.filter(
            or_(
                Location.name.like(f'%{keyword}%'),
                Location.keyword.like(f'%{keyword}%')
            )
        ).all()

        return jsonify([location.to_dict() for location in locations]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@location_bp.route('/browse', methods=['POST'])
def update_browse_count_by_post():
    """
    Update location browse count
    """
    try:
        data = request.get_json()

        # 验证必要字段
        if not data or not data.get('user_id') or not data.get('location_id'):
            return jsonify({'error': 'Missing required fields'}), 400

        user_id = data.get('user_id')
        location_id = data.get('location_id')

        # 检查用户和地点是否存在
        user = User.query.get(user_id)
        location = Location.query.get(location_id)

        if not user or not location:
            return jsonify({'error': 'User or location not found'}), 404

        # 查找或创建浏览记录
        browse_count = LocationBrowseCount.query.filter_by(
            user_id=user_id,
            location_id=location_id
        ).first()

        if browse_count:
            # 更新现有记录
            browse_count.count += 1
        else:
            # 创建新记录
            browse_count = LocationBrowseCount(
                user_id=user_id,
                location_id=location_id,
                count=1
            )
            db.session.add(browse_count)

        # 添加浏览历史记录
        browse_history = LocationBrowseHistory(
            user_id=user_id,
            location_id=location_id
        )
        db.session.add(browse_history)

        # 更新地点人气
        location.popularity += 1

        db.session.commit()

        return success({}, 'Browse count updated successfully')
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
