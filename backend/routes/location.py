from flask import Blueprint, request, jsonify
from models.location import Location, LocationBrowseCount
from models.user import User
from models.location_browse import LocationBrowseHistory
from utils.database import db
from utils.response import success, error
from sqlalchemy import text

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

@location_bp.route('/<int:location_id>', methods=['GET'])
def get_location(location_id):
    """
    Get location by ID
    """
    try:
        location = Location.query.get(location_id)
        if not location:
            return jsonify({'error': 'Location not found'}), 404
        return success(location.to_dict(), 'Location retrieved successfully')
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
        # 获取查询参数
        name = request.args.get('name', '')
        type_val = request.args.get('type', '')
        keyword = request.args.get('keyword', '')
        sort_order = request.args.get('sortOrder', '0')

        print(f"Query parameters: name={name}, type={type_val}, keyword={keyword}, sortOrder={sort_order}")

        # 构建基本查询
        locations = []

        # 构建SQL查询字符串
        params = {}
        sql_parts = ["SELECT * FROM locations WHERE 1=1"]

        # 添加名称过滤
        if name:
            sql_parts.append("AND name LIKE :name")
            params['name'] = f"%{name}%"
            print(f"Added name filter: {name}")

        # 添加类型过滤
        if type_val and type_val.isdigit():
            sql_parts.append("AND type = :type")
            params['type'] = int(type_val)
            print(f"Added type filter: {type_val}")

        # 添加关键词过滤
        if keyword:
            # 同时搜索名称和关键词字段
            sql_parts.append("AND (name LIKE :keyword OR keyword LIKE :keyword)")
            params['keyword'] = f"%{keyword}%"
            print(f"Added keyword filter: {keyword}")

        # 添加排序
        if sort_order and sort_order.isdigit():
            sort_int = int(sort_order)
            if sort_int == 0:  # 按人气排序
                sql_parts.append("ORDER BY popularity DESC")
                print("Added sorting: popularity (desc)")
            elif sort_int == 1:  # 按评价排序
                sql_parts.append("ORDER BY evaluation DESC")
                print("Added sorting: evaluation (desc)")
        else:
            # 默认按人气排序
            sql_parts.append("ORDER BY popularity DESC")
            print("Added default sorting: popularity (desc)")

        # 组合SQL查询
        sql_query = text(" ".join(sql_parts))

        # 执行查询
        print(f"Executing SQL: {sql_query} with params: {params}")
        result = db.session.execute(sql_query, params)

        # 处理结果
        for row in result:
            location = {
                'location_id': row[0],
                'name': row[1],
                'type': row[2],
                'keyword': row[3],
                'popularity': row[4],
                'evaluation': row[5]
            }
            locations.append(location)

        print(f"Query returned {len(locations)} locations")

        # 如果没有结果且有关键词，尝试更宽松的搜索
        if not locations and keyword:
            print("No results found, trying more relaxed search...")

            # 拆分关键词
            keywords = keyword.split()
            if keywords:
                # 构建OR条件
                keyword_conditions = []
                for i, kw in enumerate(keywords):
                    if len(kw) >= 2:  # 只使用长度至少为2的关键词
                        param_name = f"kw{i}"
                        keyword_conditions.append(f"name LIKE :{param_name} OR keyword LIKE :{param_name}")
                        params[param_name] = f"%{kw}%"

                if keyword_conditions:
                    # 重新构建查询
                    sql_query = "SELECT * FROM locations WHERE " + " OR ".join(keyword_conditions)

                    # 添加排序
                    if sort_order and sort_order.isdigit():
                        sort_int = int(sort_order)
                        if sort_int == 0:
                            sql_query += " ORDER BY popularity DESC"
                        elif sort_int == 1:
                            sql_query += " ORDER BY evaluation DESC"
                    else:
                        sql_query += " ORDER BY popularity DESC"

                    print(f"Executing relaxed SQL: {sql_query} with params: {params}")
                    result = db.session.execute(sql_query, params)

                    # 清空之前的结果并添加新结果
                    locations = []
                    for row in result:
                        location = {
                            'location_id': row[0],
                            'name': row[1],
                            'type': row[2],
                            'keyword': row[3],
                            'popularity': row[4],
                            'evaluation': row[5]
                        }
                        locations.append(location)

                    print(f"Relaxed query returned {len(locations)} locations")

        return jsonify(locations), 200
    except Exception as e:
        import traceback
        traceback.print_exc()
        error_message = str(e)
        print(f"Error in query_locations: {error_message}")
        return jsonify({'error': error_message}), 500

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

        print(f"Searching for keyword: {keyword}")

        # 使用原生SQL查询以避免SQLAlchemy的复杂条件构建
        sql_query = text("SELECT * FROM locations WHERE name LIKE :keyword OR keyword LIKE :keyword ORDER BY popularity DESC")
        params = {'keyword': f"%{keyword}%"}

        print(f"Executing SQL: {sql_query} with params: {params}")
        result = db.session.execute(sql_query, params)

        # 处理结果
        locations = []
        for row in result:
            location = {
                'location_id': row[0],
                'name': row[1],
                'type': row[2],
                'keyword': row[3],
                'popularity': row[4],
                'evaluation': row[5]
            }
            locations.append(location)

        print(f"Search returned {len(locations)} locations")

        # 如果没有结果，尝试更宽松的搜索
        if not locations:
            print("No results found, trying more relaxed search...")

            # 拆分关键词
            keywords = keyword.split()
            if keywords:
                # 构建OR条件
                keyword_conditions = []
                params = {}

                for i, kw in enumerate(keywords):
                    if len(kw) >= 2:  # 只使用长度至少为2的关键词
                        param_name = f"kw{i}"
                        keyword_conditions.append(f"name LIKE :{param_name} OR keyword LIKE :{param_name}")
                        params[param_name] = f"%{kw}%"

                if keyword_conditions:
                    # 重新构建查询
                    sql_parts = ["SELECT * FROM locations WHERE"]
                    sql_parts.append(" OR ".join(keyword_conditions))
                    sql_parts.append("ORDER BY popularity DESC")
                    sql_query = text(" ".join(sql_parts))

                    print(f"Executing relaxed SQL: {sql_query} with params: {params}")
                    result = db.session.execute(sql_query, params)

                    # 处理结果
                    locations = []
                    for row in result:
                        location = {
                            'location_id': row[0],
                            'name': row[1],
                            'type': row[2],
                            'keyword': row[3],
                            'popularity': row[4],
                            'evaluation': row[5]
                        }
                        locations.append(location)

                    print(f"Relaxed search returned {len(locations)} locations")

            # 如果仍然没有结果，返回热门地点
            if not locations:
                print("Still no results, returning top 10 popular locations")
                sql_query = text("SELECT * FROM locations ORDER BY popularity DESC LIMIT 10")
                result = db.session.execute(sql_query)

                locations = []
                for row in result:
                    location = {
                        'location_id': row[0],
                        'name': row[1],
                        'type': row[2],
                        'keyword': row[3],
                        'popularity': row[4],
                        'evaluation': row[5]
                    }
                    locations.append(location)

                print(f"Returned {len(locations)} popular locations")

        return jsonify(locations), 200
    except Exception as e:
        import traceback
        traceback.print_exc()
        error_message = str(e)
        print(f"Error in search_locations: {error_message}")
        return jsonify({'error': error_message}), 500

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
