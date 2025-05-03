from flask import Blueprint, request
from models.location import Location
from models.user import User
from utils.database import db
from utils.response import success, error
from sqlalchemy import text
from collections import defaultdict

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/popular', methods=['GET'])
@recommend_bp.route('/popularity', methods=['GET'])  # 添加别名以兼容文档
def get_popular_locations():
    """
    获取热门地点推荐
    根据地点的人气（popularity）排序，返回前10个热门地点
    """
    try:
        # 获取请求参数
        limit = request.args.get('limit', 10, type=int)
        type_val = request.args.get('type')

        # 构建查询
        query = Location.query

        # 如果指定了类型，添加类型过滤
        if type_val is not None:
            if isinstance(type_val, str) and type_val.isdigit():
                type_val = int(type_val)
            query = query.filter(Location.type == type_val)

        # 按人气排序并限制结果数量
        popular_locations = query.order_by(
            Location.popularity.desc()
        ).limit(limit).all()

        # 如果没有找到地点，返回空列表
        if not popular_locations:
            return success({'recommendations': []}, 'No popular locations found')

        # 将地点转换为字典列表
        locations = [location.to_dict() for location in popular_locations]

        return success({'recommendations': locations}, 'Popular locations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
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
            text("""
            SELECT location_id, COUNT(*) as count
            FROM location_browse_history
            WHERE user_id = :user_id
            GROUP BY location_id
            """),
            {'user_id': user_id}
        ).fetchall()

        # 如果用户没有浏览历史，返回热门地点
        if not browse_history:
            return get_popular_locations()

        # 获取与当前用户有相似浏览历史的用户
        similar_users = db.session.execute(
            text("""
            SELECT DISTINCT user_id
            FROM location_browse_history
            WHERE location_id IN (
                SELECT location_id
                FROM location_browse_history
                WHERE user_id = :user_id
            ) AND user_id != :user_id
            """),
            {'user_id': user_id}
        ).fetchall()

        # 如果没有相似用户，返回热门地点
        if not similar_users:
            return get_popular_locations()

        # 获取相似用户浏览过，但当前用户没有浏览过的地点
        similar_user_ids = [user[0] for user in similar_users]
        # 确保 similar_user_ids 不为空，如果为空则使用一个不存在的用户ID
        if not similar_user_ids:
            similar_user_ids = [-1]  # 使用一个不存在的用户ID
        recommended_locations = db.session.execute(
            text("""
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
            """),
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

        return success({'recommendations': locations}, 'Collaborative recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving collaborative recommendations: {str(e)}')

@recommend_bp.route('/content', methods=['POST'])
def get_content_recommendations():
    """
    基于内容的地点推荐
    根据用户浏览历史和地点内容特征进行推荐
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)  # 默认返回10个推荐

        # 检查用户是否存在
        user = User.query.get(user_id)
        if not user:
            return error('User not found')

        # 获取用户浏览过的地点
        browse_history = db.session.execute(
            text("""
            SELECT location_id
            FROM location_browse_history
            WHERE user_id = :user_id
            GROUP BY location_id
            """),
            {'user_id': user_id}
        ).fetchall()

        # 如果用户没有浏览历史，返回热门地点
        if not browse_history:
            return get_popular_locations()

        # 获取用户浏览过的地点的关键词和类型
        browsed_location_ids = [location[0] for location in browse_history]
        browsed_locations = Location.query.filter(Location.location_id.in_(browsed_location_ids)).all()

        # 收集所有关键词和类型
        all_keywords = []
        location_types = set()
        for location in browsed_locations:
            if location.keyword:
                all_keywords.extend(location.keyword.split(','))
            location_types.add(location.type)

        # 统计关键词频率
        keyword_counts = defaultdict(int)
        for keyword in all_keywords:
            keyword_counts[keyword.strip()] += 1

        # 获取最常见的关键词（最多5个）
        top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        top_keywords = [k for k, _ in top_keywords]

        # 构建查询条件
        query = Location.query.filter(Location.location_id.notin_(browsed_location_ids))

        # 如果有关键词，添加关键词条件
        keyword_conditions = []
        for keyword in top_keywords:
            keyword_conditions.append(Location.keyword.like(f'%{keyword}%'))

        if keyword_conditions:
            query = query.filter(db.or_(*keyword_conditions))

        # 如果有类型，添加类型条件
        if location_types:
            query = query.filter(Location.type.in_(location_types))

        # 获取推荐地点
        recommended_locations = query.order_by(Location.popularity.desc()).limit(limit).all()

        # 如果没有找到推荐地点，返回热门地点
        if not recommended_locations:
            # 获取人气最高的地点，排除已浏览过的
            recommended_locations = Location.query.filter(
                Location.location_id.notin_(browsed_location_ids)
            ).order_by(Location.popularity.desc()).limit(limit).all()

            # 如果仍然没有，返回热门地点
            if not recommended_locations:
                return get_popular_locations()

        # 将地点转换为字典列表，并添加相似度分数
        locations = []
        for location in recommended_locations:
            location_dict = location.to_dict()

            # 计算相似度分数（简化版）
            similarity = 0.0
            if location.keyword:
                location_keywords = [k.strip() for k in location.keyword.split(',')]
                # 计算关键词匹配度
                matching_keywords = set(location_keywords) & set(top_keywords)
                if top_keywords:
                    similarity += len(matching_keywords) / len(top_keywords) * 0.7

            # 类型匹配加分
            if location.type in location_types:
                similarity += 0.3

            location_dict['similarity'] = round(similarity, 2)
            locations.append(location_dict)

        # 按相似度排序
        locations.sort(key=lambda x: x['similarity'], reverse=True)

        return success({'recommendations': locations}, 'Content-based recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving content-based recommendations: {str(e)}')

@recommend_bp.route('/hybrid', methods=['POST'])
def get_hybrid_recommendations():
    """
    混合推荐
    结合内容推荐、协同过滤和热度推荐的混合推荐
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)  # 默认返回10个推荐

        # 获取权重
        weights = data.get('weights', {})
        content_weight = weights.get('content', 1.0)
        collaborative_weight = weights.get('collaborative', 1.0)
        popularity_weight = weights.get('popularity', 1.0)

        # 检查用户是否存在
        user = User.query.get(user_id)
        if not user:
            return error('User not found')

        # 获取基于内容的推荐
        try:
            # 直接调用内容推荐函数的内部逻辑
            content_recommendations = []

            # 获取用户浏览过的地点
            browse_history = db.session.execute(
                text("""
                SELECT location_id
                FROM location_browse_history
                WHERE user_id = :user_id
                GROUP BY location_id
                """),
                {'user_id': user_id}
            ).fetchall()

            if browse_history:
                # 获取用户浏览过的地点的关键词和类型
                browsed_location_ids = [location[0] for location in browse_history]
                browsed_locations = Location.query.filter(Location.location_id.in_(browsed_location_ids)).all()

                # 收集所有关键词和类型
                all_keywords = []
                location_types = set()
                for location in browsed_locations:
                    if location.keyword:
                        all_keywords.extend(location.keyword.split(','))
                    location_types.add(location.type)

                # 统计关键词频率
                keyword_counts = defaultdict(int)
                for keyword in all_keywords:
                    keyword_counts[keyword.strip()] += 1

                # 获取最常见的关键词（最多5个）
                top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:5]
                top_keywords = [k for k, _ in top_keywords]

                # 构建查询条件
                query = Location.query.filter(Location.location_id.notin_(browsed_location_ids))

                # 如果有关键词，添加关键词条件
                keyword_conditions = []
                for keyword in top_keywords:
                    keyword_conditions.append(Location.keyword.like(f'%{keyword}%'))

                if keyword_conditions:
                    query = query.filter(db.or_(*keyword_conditions))

                # 如果有类型，添加类型条件
                if location_types:
                    query = query.filter(Location.type.in_(location_types))

                # 获取推荐地点
                recommended_locations = query.order_by(Location.popularity.desc()).limit(limit * 2).all()

                if recommended_locations:
                    # 将地点转换为字典列表，并添加相似度分数
                    for location in recommended_locations:
                        location_dict = location.to_dict()

                        # 计算相似度分数（简化版）
                        similarity = 0.0
                        if location.keyword:
                            location_keywords = [k.strip() for k in location.keyword.split(',')]
                            # 计算关键词匹配度
                            matching_keywords = set(location_keywords) & set(top_keywords)
                            if top_keywords:
                                similarity += len(matching_keywords) / len(top_keywords) * 0.7

                        # 类型匹配加分
                        if location.type in location_types:
                            similarity += 0.3

                        location_dict['similarity'] = round(similarity, 2)
                        content_recommendations.append(location_dict)

                    # 按相似度排序
                    content_recommendations.sort(key=lambda x: x['similarity'], reverse=True)
        except Exception as e:
            print(f"Error getting content recommendations: {e}")
            import traceback
            traceback.print_exc()
            content_recommendations = []

        # 获取基于协同过滤的推荐
        try:
            collaborative_recommendations = []

            # 获取用户浏览过的地点
            browse_history = db.session.execute(
                text("""
                SELECT location_id
                FROM location_browse_history
                WHERE user_id = :user_id
                GROUP BY location_id
                """),
                {'user_id': user_id}
            ).fetchall()

            if browse_history:
                # 获取用户浏览过的地点ID列表
                user_location_ids = [location[0] for location in browse_history]

                # 找到浏览过相同地点的其他用户
                similar_users = db.session.execute(
                    text("""
                    SELECT DISTINCT user_id
                    FROM location_browse_history
                    WHERE location_id IN :location_ids
                    AND user_id != :user_id
                    """),
                    {
                        'location_ids': tuple(user_location_ids) if len(user_location_ids) > 1 else (user_location_ids[0],),
                        'user_id': user_id
                    }
                ).fetchall()

                if similar_users:
                    # 获取相似用户ID列表
                    similar_user_ids = [user[0] for user in similar_users]

                    # 获取相似用户浏览过但当前用户未浏览过的地点
                    recommended_locations = db.session.execute(
                        text("""
                        SELECT l.*, COUNT(lbh.user_id) as browse_count
                        FROM locations l
                        JOIN location_browse_history lbh ON l.location_id = lbh.location_id
                        WHERE lbh.user_id IN :similar_users
                        AND l.location_id NOT IN :user_locations
                        GROUP BY l.location_id
                        ORDER BY browse_count DESC
                        LIMIT :limit
                        """),
                        {
                            'similar_users': tuple(similar_user_ids) if len(similar_user_ids) > 1 else (similar_user_ids[0],),
                            'user_locations': tuple(user_location_ids) if len(user_location_ids) > 1 else (user_location_ids[0],),
                            'limit': limit * 2
                        }
                    ).fetchall()

                    if recommended_locations:
                        # 将地点转换为字典列表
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
                            collaborative_recommendations.append(location_dict)
        except Exception as e:
            print(f"Error getting collaborative recommendations: {e}")
            import traceback
            traceback.print_exc()
            collaborative_recommendations = []

        # 获取基于热度的推荐
        try:
            # 直接获取热门地点
            popular_locations = Location.query.order_by(
                Location.popularity.desc()
            ).limit(limit * 2).all()

            # 将地点转换为字典列表
            popularity_recommendations = [location.to_dict() for location in popular_locations]
        except Exception as e:
            print(f"Error getting popularity recommendations: {e}")
            import traceback
            traceback.print_exc()
            popularity_recommendations = []

        # 如果所有推荐都为空，返回热门地点
        if not content_recommendations and not collaborative_recommendations and not popularity_recommendations:
            return get_popular_locations()

        # 合并所有推荐结果
        all_recommendations = {}

        # 添加基于内容的推荐
        for rec in content_recommendations:
            location_id = rec['location_id']
            if location_id not in all_recommendations:
                all_recommendations[location_id] = {
                    'location': rec,
                    'content_score': rec.get('similarity', 0.5),
                    'collaborative_score': 0,
                    'popularity_score': 0
                }

        # 添加基于协同过滤的推荐
        for rec in collaborative_recommendations:
            location_id = rec['location_id']
            if location_id not in all_recommendations:
                all_recommendations[location_id] = {
                    'location': rec,
                    'content_score': 0,
                    'collaborative_score': rec.get('browse_count', 1) / 10,  # 归一化
                    'popularity_score': 0
                }
            else:
                all_recommendations[location_id]['collaborative_score'] = rec.get('browse_count', 1) / 10

        # 添加基于热度的推荐
        for rec in popularity_recommendations:
            location_id = rec['location_id']
            # 计算热度分数（归一化）
            max_popularity = 1000  # 假设最大人气值
            popularity_score = min(rec.get('popularity', 0) / max_popularity, 1.0)

            if location_id not in all_recommendations:
                all_recommendations[location_id] = {
                    'location': rec,
                    'content_score': 0,
                    'collaborative_score': 0,
                    'popularity_score': popularity_score
                }
            else:
                all_recommendations[location_id]['popularity_score'] = popularity_score

        # 计算加权分数
        for location_id, data in all_recommendations.items():
            data['score'] = (
                data['content_score'] * content_weight +
                data['collaborative_score'] * collaborative_weight +
                data['popularity_score'] * popularity_weight
            ) / (content_weight + collaborative_weight + popularity_weight)

        # 按分数排序并限制结果数量
        sorted_recommendations = sorted(
            all_recommendations.values(),
            key=lambda x: x['score'],
            reverse=True
        )[:limit]

        # 格式化结果
        result = []
        for rec in sorted_recommendations:
            location = rec['location']
            location['score'] = round(rec['score'], 2)
            result.append(location)

        return success({'recommendations': result}, 'Hybrid recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving hybrid recommendations: {str(e)}')

@recommend_bp.route('/similar_users', methods=['POST'])
def get_similar_users():
    """
    获取与指定用户相似的用户列表
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)  # 默认返回10个相似用户

        # 检查用户是否存在
        user = User.query.get(user_id)
        if not user:
            return error('User not found')

        # 获取用户浏览过的地点
        user_browse_history = db.session.execute(
            text("""
            SELECT location_id, COUNT(*) as count
            FROM location_browse_history
            WHERE user_id = :user_id
            GROUP BY location_id
            """),
            {'user_id': user_id}
        ).fetchall()

        # 如果用户没有浏览历史，返回错误
        if not user_browse_history:
            return error('User has no browse history')

        # 获取用户浏览过的地点ID
        user_locations = {location[0]: location[1] for location in user_browse_history}

        # 获取所有其他用户
        other_users = User.query.filter(User.user_id != user_id).all()

        # 计算用户相似度
        user_similarities = []
        for other_user in other_users:
            # 获取其他用户的浏览历史
            other_user_browse_history = db.session.execute(
                text("""
                SELECT location_id, COUNT(*) as count
                FROM location_browse_history
                WHERE user_id = :user_id
                GROUP BY location_id
                """),
                {'user_id': other_user.user_id}
            ).fetchall()

            # 如果其他用户没有浏览历史，跳过
            if not other_user_browse_history:
                continue

            # 获取其他用户浏览过的地点ID
            other_user_locations = {location[0]: location[1] for location in other_user_browse_history}

            # 计算共同浏览的地点
            common_locations = set(user_locations.keys()) & set(other_user_locations.keys())

            # 如果没有共同浏览的地点，跳过
            if not common_locations:
                continue

            # 计算相似度（简化版）
            similarity = len(common_locations) / (len(user_locations) + len(other_user_locations) - len(common_locations))

            user_similarities.append({
                'user_id': other_user.user_id,
                'username': other_user.username,
                'similarity': round(similarity, 2)
            })

        # 如果没有相似用户，返回空列表
        if not user_similarities:
            return success({'similar_users': []}, 'No similar users found')

        # 按相似度排序并限制结果数量
        user_similarities.sort(key=lambda x: x['similarity'], reverse=True)
        user_similarities = user_similarities[:limit]

        return success({'similar_users': user_similarities}, 'Similar users retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving similar users: {str(e)}')
