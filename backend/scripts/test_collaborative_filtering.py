"""
景点推荐协同过滤功能测试脚本

此脚本用于测试景点推荐系统的协同过滤功能。它会：
1. 创建测试用户和浏览历史数据
2. 测试协同过滤推荐功能
3. 输出推荐结果和相似用户信息

使用方法：
    python scripts/test_collaborative_filtering.py
"""

import os
import sys
import json
import time
import random
import datetime
import requests
from sqlalchemy import text

# 获取当前脚本的目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 获取backend目录的路径
backend_dir = os.path.abspath(os.path.join(current_dir, '..'))
# 将backend目录添加到Python路径
sys.path.insert(0, backend_dir)

# 导入Flask应用和模型
from app import create_app
from utils.database import db
from models.user import User
from models.location import Location, LocationBrowseCount
from models.location_browse import LocationBrowseHistory
from utils.recommendation_factory import RecommendationFactory

# 服务器URL
SERVER_URL = "http://localhost:5000"

def create_test_app():
    """创建测试应用"""
    app = create_app()
    return app

def add_test_users(app):
    """添加测试用户"""
    with app.app_context():
        # 检查是否已有用户数据
        existing_users = User.query.all()
        existing_usernames = {user.username for user in existing_users}

        print(f"已存在 {len(existing_users)} 个用户: {[user.username for user in existing_users]}")

        # 添加测试用户
        users = []
        for i in range(1, 11):
            username = f"test_user{i}"
            if username not in existing_usernames:
                user = User(
                    username=username,
                    email=f"{username}@example.com",
                    avatar="default_avatar.jpg"
                )
                user.set_password("password123")
                users.append(user)

        if users:
            try:
                db.session.add_all(users)
                db.session.commit()
                print(f"成功添加 {len(users)} 个测试用户")
            except Exception as e:
                db.session.rollback()
                print(f"添加测试用户失败: {str(e)}")
        else:
            print("没有新的测试用户需要添加")

        # 返回所有用户
        return User.query.all()

def clear_browse_history(app):
    """清空浏览历史数据"""
    with app.app_context():
        try:
            # 清空浏览历史
            LocationBrowseHistory.query.delete()
            # 清空浏览计数
            LocationBrowseCount.query.delete()
            # 重置地点热度
            locations = Location.query.all()
            for location in locations:
                location.popularity = 0

            db.session.commit()
            print("成功清空浏览历史数据")
        except Exception as e:
            db.session.rollback()
            print(f"清空浏览历史数据失败: {str(e)}")

def add_browse_history(app, users):
    """添加浏览历史数据"""
    with app.app_context():
        # 检查是否已有浏览历史数据
        existing_history = LocationBrowseHistory.query.count()
        if existing_history > 0:
            print(f"已存在 {existing_history} 条浏览历史记录")
            choice = input("是否清空现有浏览历史并添加新的测试数据？(y/n): ")
            if choice.lower() != 'y':
                print("保留现有浏览历史数据，跳过添加测试数据")
                return
            else:
                # 清空现有浏览历史
                clear_browse_history(app)

        # 检查是否有地点数据
        locations_count = Location.query.count()
        if locations_count == 0:
            print("错误：数据库中没有地点数据，请先添加地点数据")
            return

        # 获取所有地点
        locations = Location.query.all()

        # 确保有用户数据
        if not users:
            print("错误：没有用户数据，请先添加用户数据")
            return

        print(f"找到 {len(users)} 个用户")
        print(f"找到 {len(locations)} 个地点")

        # 分类地点
        school_locations = [loc for loc in locations if loc.type == 0]
        scenic_locations = [loc for loc in locations if loc.type == 1]

        if not school_locations:
            # 如果没有学校类型的地点，使用前一半地点作为学校
            school_locations = locations[:len(locations)//2]

        if not scenic_locations:
            # 如果没有景点类型的地点，使用后一半地点作为景点
            scenic_locations = locations[len(locations)//2:]

        print(f"学校类型地点: {len(school_locations)} 个")
        print(f"景点类型地点: {len(scenic_locations)} 个")

        # 添加浏览历史记录
        histories = []

        # 为每个用户添加不同的浏览历史
        import random

        # 用户1 - 喜欢学校类型的地点
        if len(users) >= 1 and school_locations:
            user1 = users[0]
            print(f"为用户 {user1.username} (ID: {user1.user_id}) 添加学校类型的浏览历史")
            for loc in school_locations[:5]:  # 最多5个学校
                for _ in range(3):  # 每个地点浏览3次
                    histories.append(LocationBrowseHistory(
                        user_id=user1.user_id,
                        location_id=loc.location_id,
                        browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                    ))

        # 用户2 - 喜欢景点类型的地点
        if len(users) >= 2 and scenic_locations:
            user2 = users[1]
            print(f"为用户 {user2.username} (ID: {user2.user_id}) 添加景点类型的浏览历史")
            for loc in scenic_locations[:5]:  # 最多5个景点
                for _ in range(3):  # 每个地点浏览3次
                    histories.append(LocationBrowseHistory(
                        user_id=user2.user_id,
                        location_id=loc.location_id,
                        browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                    ))

        # 用户3 - 混合喜好，偏向学校
        if len(users) >= 3 and school_locations and scenic_locations:
            user3 = users[2]
            print(f"为用户 {user3.username} (ID: {user3.user_id}) 添加混合类型的浏览历史（偏向学校）")
            for loc in school_locations[:3]:  # 3个学校
                histories.append(LocationBrowseHistory(
                    user_id=user3.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))
            for loc in scenic_locations[:2]:  # 2个景点
                histories.append(LocationBrowseHistory(
                    user_id=user3.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))

        # 用户4 - 混合喜好，偏向景点
        if len(users) >= 4 and school_locations and scenic_locations:
            user4 = users[3]
            print(f"为用户 {user4.username} (ID: {user4.user_id}) 添加混合类型的浏览历史（偏向景点）")
            for loc in scenic_locations[:3]:  # 3个景点
                histories.append(LocationBrowseHistory(
                    user_id=user4.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))
            for loc in school_locations[:2]:  # 2个学校
                histories.append(LocationBrowseHistory(
                    user_id=user4.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))

        # 用户5 - 与用户1相似，喜欢学校类型的地点，但有一些不同
        if len(users) >= 5 and school_locations and scenic_locations:
            user5 = users[4]
            print(f"为用户 {user5.username} (ID: {user5.user_id}) 添加与用户1相似的浏览历史")
            for loc in school_locations[:4]:  # 4个学校
                histories.append(LocationBrowseHistory(
                    user_id=user5.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))
            # 添加一个景点，使其与user1有所不同
            histories.append(LocationBrowseHistory(
                user_id=user5.user_id,
                location_id=scenic_locations[0].location_id,
                browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
            ))

        # 用户6 - 与用户2相似，喜欢景点类型的地点，但有一些不同
        if len(users) >= 6 and school_locations and scenic_locations:
            user6 = users[5]
            print(f"为用户 {user6.username} (ID: {user6.user_id}) 添加与用户2相似的浏览历史")
            for loc in scenic_locations[:4]:  # 4个景点
                histories.append(LocationBrowseHistory(
                    user_id=user6.user_id,
                    location_id=loc.location_id,
                    browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                ))
            # 添加一个学校，使其与user2有所不同
            histories.append(LocationBrowseHistory(
                user_id=user6.user_id,
                location_id=school_locations[0].location_id,
                browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
            ))

        # 其余用户 - 随机浏览
        all_locations = school_locations + scenic_locations
        for i in range(6, len(users)):
            user = users[i]
            print(f"为用户 {user.username} (ID: {user.user_id}) 添加随机浏览历史")
            # 为每个用户分配3-5个随机地点
            num_locations = random.randint(3, min(5, len(all_locations)))
            selected_locations = random.sample(all_locations, num_locations)

            for loc in selected_locations:
                # 每个地点浏览1-3次
                for _ in range(random.randint(1, 3)):
                    histories.append(LocationBrowseHistory(
                        user_id=user.user_id,
                        location_id=loc.location_id,
                        browse_time=datetime.datetime.now() - datetime.timedelta(hours=len(histories) % 24)
                    ))

        # 分批提交，避免一次提交太多数据
        batch_size = 20
        for i in range(0, len(histories), batch_size):
            batch = histories[i:i+batch_size]
            try:
                db.session.add_all(batch)
                db.session.commit()
                print(f"成功添加第 {i//batch_size + 1} 批浏览历史记录，共 {len(batch)} 条")
            except Exception as e:
                db.session.rollback()
                print(f"添加第 {i//batch_size + 1} 批浏览历史记录失败: {str(e)}")
                # 尝试逐条添加，以便找出问题
                for record in batch:
                    try:
                        db.session.add(record)
                        db.session.commit()
                        print(f"  成功添加记录: 用户ID={record.user_id}, 地点ID={record.location_id}")
                    except Exception as e2:
                        db.session.rollback()
                        print(f"  添加记录失败: 用户ID={record.user_id}, 地点ID={record.location_id}, 错误: {str(e2)}")

        # 更新浏览计数
        update_browse_counts(app)

def update_browse_counts(app):
    """更新浏览计数表"""
    with app.app_context():
        try:
            # 清空现有计数
            LocationBrowseCount.query.delete()
            db.session.commit()
            print("已清空现有浏览计数记录")

            # 统计浏览次数并插入
            sql = """
            INSERT INTO location_browse_counts (user_id, location_id, count)
            SELECT user_id, location_id, COUNT(*) as count
            FROM location_browse_history
            GROUP BY user_id, location_id
            """
            db.session.execute(text(sql))

            # 更新地点热度
            sql = """
            UPDATE locations l
            SET popularity = (
                SELECT COUNT(*)
                FROM location_browse_history lbh
                WHERE lbh.location_id = l.location_id
            )
            """
            db.session.execute(text(sql))
            db.session.commit()

            # 统计更新了多少条记录
            count_records = LocationBrowseCount.query.count()
            print(f"成功更新 {count_records} 条浏览计数记录")

        except Exception as e:
            db.session.rollback()
            print(f"更新浏览计数失败: {str(e)}")

def test_similar_users(app, user_id=1):
    """测试相似用户功能"""
    with app.app_context():
        # 获取推荐系统
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # 刷新数据
        recommendation_system.refresh_all_data(force=True)

        # 获取相似用户
        similar_users = recommendation_system.find_similar_users(user_id, limit=5)

        print(f"\n用户{user_id}的相似用户:")
        if similar_users:
            for similar_user_id, similarity in similar_users:
                print(f"  用户{similar_user_id}: 相似度 {similarity:.4f}")
        else:
            print("  没有找到相似用户（可能是因为只有一个用户）")

        return similar_users

def test_collaborative_filtering(app, user_id=1):
    """测试协同过滤推荐功能并详细解释推荐过程"""
    with app.app_context():
        # 获取推荐系统
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # 刷新数据
        recommendation_system.refresh_all_data(force=True)

        # 获取用户浏览历史
        user_history = recommendation_system.user_browse_history.get(user_id, {})
        user_locations = set(user_history.keys())

        # 获取用户信息
        user = User.query.get(user_id)
        username = user.username if user else f"用户{user_id}"

        print(f"\n===== {username} (ID: {user_id}) 的协同过滤推荐分析 =====")

        # 显示用户浏览历史
        print(f"\n1. {username}的浏览历史:")
        if user_history:
            for loc_id, count in user_history.items():
                location = recommendation_system.locations.get(loc_id)
                if location:
                    print(f"  • 地点{loc_id} ({location.name}): 浏览{count}次, 类型: {'学校' if location.type == 0 else '景点'}")
        else:
            print("  • 没有浏览历史")

        # 获取相似用户
        similar_users = recommendation_system.find_similar_users(user_id, limit=5)

        # 显示相似用户
        print(f"\n2. 与{username}相似的用户:")
        if similar_users:
            for similar_user_id, similarity in similar_users:
                similar_user = User.query.get(similar_user_id)
                similar_username = similar_user.username if similar_user else f"用户{similar_user_id}"
                print(f"  • {similar_username} (ID: {similar_user_id}): 相似度 {similarity:.4f}")

                # 显示相似用户的浏览历史
                similar_user_history = recommendation_system.user_browse_history.get(similar_user_id, {})
                if similar_user_history:
                    print(f"    浏览历史:")
                    for loc_id, count in similar_user_history.items():
                        location = recommendation_system.locations.get(loc_id)
                        if location:
                            print(f"    - 地点{loc_id} ({location.name}): 浏览{count}次, 类型: {'学校' if location.type == 0 else '景点'}")
        else:
            print("  • 没有找到相似用户")

        # 获取协同过滤推荐
        recommendations = recommendation_system.get_collaborative_filtering_recommendations(user_id, limit=5)

        # 显示推荐结果
        print(f"\n3. 基于协同过滤的推荐结果:")
        if recommendations:
            for location_id, score in recommendations:
                location = recommendation_system.locations.get(location_id)
                if location:
                    # 查找哪些相似用户浏览过这个地点
                    recommenders = []
                    for similar_user_id, similarity in similar_users:
                        similar_user_history = recommendation_system.user_browse_history.get(similar_user_id, {})
                        if location_id in similar_user_history:
                            similar_user = User.query.get(similar_user_id)
                            similar_username = similar_user.username if similar_user else f"用户{similar_user_id}"
                            recommenders.append(f"{similar_username} (相似度: {similarity:.2f}, 浏览次数: {similar_user_history[location_id]})")

                    # 显示推荐地点信息
                    print(f"  • 地点{location_id} ({location.name}): 分数 {score:.4f}, 类型: {'学校' if location.type == 0 else '景点'}")

                    # 显示推荐原因
                    if recommenders:
                        print(f"    推荐原因: 以下相似用户浏览过此地点:")
                        for recommender in recommenders:
                            print(f"    - {recommender}")
                    else:
                        print(f"    推荐原因: 此地点很受欢迎")
        else:
            print("  • 没有推荐结果")

        # 解释协同过滤的工作原理
        print(f"\n4. 协同过滤工作原理解释:")
        print("  • 步骤1: 找到与当前用户浏览习惯相似的其他用户")
        print("  • 步骤2: 分析这些相似用户浏览过但当前用户未浏览的地点")
        print("  • 步骤3: 根据相似用户的相似度和浏览次数计算推荐分数")
        print("  • 步骤4: 返回分数最高的地点作为推荐结果")

        # 判断协同过滤是否有效
        if not user_history:
            print("\n协同过滤效果评估: 由于用户没有浏览历史，协同过滤退化为热门推荐")
        elif not similar_users:
            print("\n协同过滤效果评估: 由于没有找到相似用户，协同过滤退化为热门推荐")
        elif not recommendations:
            print("\n协同过滤效果评估: 没有找到适合推荐的地点")
        else:
            # 检查推荐的地点类型是否与用户浏览历史的地点类型不同
            user_location_types = {}
            for loc_id in user_locations:
                location = recommendation_system.locations.get(loc_id)
                if location:
                    loc_type = location.type
                    user_location_types[loc_type] = user_location_types.get(loc_type, 0) + 1

            recommended_location_types = {}
            for loc_id, _ in recommendations:
                location = recommendation_system.locations.get(loc_id)
                if location:
                    loc_type = location.type
                    recommended_location_types[loc_type] = recommended_location_types.get(loc_type, 0) + 1

            # 判断是否推荐了用户未浏览过的类型
            has_new_types = False
            for loc_type in recommended_location_types:
                if loc_type not in user_location_types:
                    has_new_types = True
                    break

            if has_new_types:
                print("\n协同过滤效果评估: 有效 - 推荐了用户未浏览过类型的地点")
            else:
                # 检查是否推荐了用户未浏览过的地点
                has_new_locations = False
                for loc_id, _ in recommendations:
                    if loc_id not in user_locations:
                        has_new_locations = True
                        break

                if has_new_locations:
                    print("\n协同过滤效果评估: 有效 - 推荐了用户未浏览过的地点")
                else:
                    print("\n协同过滤效果评估: 无效 - 只推荐了用户已浏览过的地点")

        return recommendations

def test_content_based(app, user_id=1):
    """测试基于内容的推荐功能并详细解释推荐过程"""
    with app.app_context():
        # 获取推荐系统
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # 刷新数据
        recommendation_system.refresh_all_data(force=True)

        # 获取用户浏览历史
        user_history = recommendation_system.user_browse_history.get(user_id, {})
        user_locations = set(user_history.keys())

        # 获取用户信息
        user = User.query.get(user_id)
        username = user.username if user else f"用户{user_id}"

        print(f"\n===== {username} (ID: {user_id}) 的基于内容的推荐分析 =====")

        # 显示用户浏览历史
        print(f"\n1. {username}的浏览历史:")
        if user_history:
            for loc_id, count in user_history.items():
                location = recommendation_system.locations.get(loc_id)
                if location:
                    print(f"  • 地点{loc_id} ({location.name}): 浏览{count}次, 类型: {'学校' if location.type == 0 else '景点'}")
                    if location.keyword:
                        print(f"    关键词: {location.keyword}")
        else:
            print("  • 没有浏览历史")

        # 获取基于内容的推荐
        recommendations = recommendation_system.get_content_based_recommendations(user_id, limit=5)

        # 显示推荐结果
        print(f"\n2. 基于内容的推荐结果:")
        if recommendations:
            for location_id, score in recommendations:
                location = recommendation_system.locations.get(location_id)
                if location:
                    # 显示推荐地点信息
                    print(f"  • 地点{location_id} ({location.name}): 分数 {score:.4f}, 类型: {'学校' if location.type == 0 else '景点'}")
                    if location.keyword:
                        print(f"    关键词: {location.keyword}")

                    # 查找与用户浏览过的地点的相似之处
                    similar_locations = []
                    for loc_id in user_locations:
                        browsed_location = recommendation_system.locations.get(loc_id)
                        if browsed_location and browsed_location.type == location.type:
                            similar_locations.append(f"{browsed_location.name} (ID: {loc_id}, 类型: {'学校' if browsed_location.type == 0 else '景点'})")

                    # 显示推荐原因
                    if similar_locations:
                        print(f"    推荐原因: 与您浏览过的以下地点类型相似:")
                        for similar_location in similar_locations[:3]:  # 最多显示3个
                            print(f"    - {similar_location}")
                    else:
                        print(f"    推荐原因: 此地点与您的兴趣相符")
        else:
            print("  • 没有推荐结果")

        # 解释基于内容的推荐工作原理
        print(f"\n3. 基于内容的推荐工作原理解释:")
        print("  • 步骤1: 分析用户浏览过的地点的特征（类型、关键词等）")
        print("  • 步骤2: 寻找具有相似特征但用户未浏览过的地点")
        print("  • 步骤3: 根据特征相似度计算推荐分数")
        print("  • 步骤4: 返回分数最高的地点作为推荐结果")

        # 判断基于内容的推荐是否有效
        if not user_history:
            print("\n基于内容的推荐效果评估: 由于用户没有浏览历史，基于内容的推荐退化为热门推荐")
        elif not recommendations:
            print("\n基于内容的推荐效果评估: 没有找到适合推荐的地点")
        else:
            # 检查推荐的地点是否与用户浏览历史的地点有相似之处
            has_similar_features = False
            for loc_id, _ in recommendations:
                if loc_id not in user_locations:  # 确保不推荐已浏览过的地点
                    location = recommendation_system.locations.get(loc_id)
                    if location:
                        for browsed_loc_id in user_locations:
                            browsed_location = recommendation_system.locations.get(browsed_loc_id)
                            if browsed_location and browsed_location.type == location.type:
                                has_similar_features = True
                                break
                if has_similar_features:
                    break

            if has_similar_features:
                print("\n基于内容的推荐效果评估: 有效 - 推荐了与用户浏览历史相似的地点")
            else:
                print("\n基于内容的推荐效果评估: 无效 - 推荐的地点与用户浏览历史无明显相似之处")

        return recommendations

def compare_recommendations(app, user_id):
    """比较协同过滤和基于内容的推荐结果"""
    with app.app_context():
        # 获取推荐系统
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # 刷新数据
        recommendation_system.refresh_all_data(force=True)

        # 获取用户信息
        user = User.query.get(user_id)
        username = user.username if user else f"用户{user_id}"

        print(f"\n===== {username} (ID: {user_id}) 的推荐方法比较 =====")

        # 获取协同过滤推荐
        cf_recommendations = recommendation_system.get_collaborative_filtering_recommendations(user_id, limit=5)
        cf_locations = {loc_id: score for loc_id, score in cf_recommendations}

        # 获取基于内容的推荐
        cb_recommendations = recommendation_system.get_content_based_recommendations(user_id, limit=5)
        cb_locations = {loc_id: score for loc_id, score in cb_recommendations}

        # 找出两种方法共同推荐的地点
        common_locations = set(cf_locations.keys()) & set(cb_locations.keys())

        # 找出协同过滤独有的推荐
        cf_only_locations = set(cf_locations.keys()) - common_locations

        # 找出基于内容独有的推荐
        cb_only_locations = set(cb_locations.keys()) - common_locations

        # 显示比较结果
        print("\n1. 两种推荐方法的比较:")
        print(f"  • 协同过滤推荐数量: {len(cf_locations)}")
        print(f"  • 基于内容推荐数量: {len(cb_locations)}")
        print(f"  • 共同推荐数量: {len(common_locations)}")
        print(f"  • 协同过滤独有推荐数量: {len(cf_only_locations)}")
        print(f"  • 基于内容独有推荐数量: {len(cb_only_locations)}")

        # 显示共同推荐的地点
        if common_locations:
            print("\n2. 两种方法共同推荐的地点:")
            for loc_id in common_locations:
                location = recommendation_system.locations.get(loc_id)
                if location:
                    print(f"  • 地点{loc_id} ({location.name})")
                    print(f"    - 协同过滤分数: {cf_locations[loc_id]:.4f}")
                    print(f"    - 基于内容分数: {cb_locations[loc_id]:.4f}")

        # 显示协同过滤独有的推荐
        if cf_only_locations:
            print("\n3. 协同过滤独有的推荐:")
            for loc_id in cf_only_locations:
                location = recommendation_system.locations.get(loc_id)
                if location:
                    print(f"  • 地点{loc_id} ({location.name}): 分数 {cf_locations[loc_id]:.4f}")

        # 显示基于内容独有的推荐
        if cb_only_locations:
            print("\n4. 基于内容独有的推荐:")
            for loc_id in cb_only_locations:
                location = recommendation_system.locations.get(loc_id)
                if location:
                    print(f"  • 地点{loc_id} ({location.name}): 分数 {cb_locations[loc_id]:.4f}")

        # 分析结果
        print("\n5. 分析结果:")
        if len(common_locations) > 0:
            print("  • 两种推荐方法有一定的重叠，说明它们在某些情况下会得出相似的结论")
        else:
            print("  • 两种推荐方法没有重叠，说明它们关注的特征完全不同")

        if len(cf_only_locations) > 0:
            print("  • 协同过滤能够发现基于内容无法发现的推荐，这些可能是基于用户行为模式而非内容特征的推荐")

        if len(cb_only_locations) > 0:
            print("  • 基于内容能够发现协同过滤无法发现的推荐，这些可能是基于内容特征而非用户行为模式的推荐")

        # 总结
        print("\n6. 总结:")
        print("  • 协同过滤优势: 能够发现基于用户行为模式的隐含兴趣，不需要内容特征")
        print("  • 基于内容优势: 能够基于内容特征进行推荐，不受冷启动问题影响")
        print("  • 最佳实践: 结合两种方法，形成混合推荐系统，取长补短")

def run_tests(app, users):
    """运行所有测试"""
    print("开始测试景点推荐系统的协同过滤功能...")

    # 确保有用户数据
    if not users:
        print("错误：没有用户数据，无法进行测试")
        return

    # 测试用户1（喜欢学校类型的地点）
    user1 = users[0]
    print(f"\n===== 测试用户 {user1.username} (ID: {user1.user_id})（喜欢学校类型的地点）=====")
    test_similar_users(app, user_id=user1.user_id)
    test_collaborative_filtering(app, user_id=user1.user_id)
    test_content_based(app, user_id=user1.user_id)
    compare_recommendations(app, user_id=user1.user_id)

    # 如果有第二个用户，测试第二个用户（喜欢景点类型的地点）
    if len(users) > 1:
        user2 = users[1]
        print(f"\n===== 测试用户 {user2.username} (ID: {user2.user_id})（喜欢景点类型的地点）=====")
        test_similar_users(app, user_id=user2.user_id)
        test_collaborative_filtering(app, user_id=user2.user_id)
        test_content_based(app, user_id=user2.user_id)
        compare_recommendations(app, user_id=user2.user_id)

    # 如果有第五个用户，测试第五个用户（与用户1相似）
    if len(users) > 4:
        user5 = users[4]
        print(f"\n===== 测试用户 {user5.username} (ID: {user5.user_id})（与用户1相似）=====")
        test_similar_users(app, user_id=user5.user_id)
        test_collaborative_filtering(app, user_id=user5.user_id)
        compare_recommendations(app, user_id=user5.user_id)

    # 如果有第六个用户，测试第六个用户（与用户2相似）
    if len(users) > 5:
        user6 = users[5]
        print(f"\n===== 测试用户 {user6.username} (ID: {user6.user_id})（与用户2相似）=====")
        test_similar_users(app, user_id=user6.user_id)
        test_collaborative_filtering(app, user_id=user6.user_id)
        compare_recommendations(app, user_id=user6.user_id)

    print("\n测试完成！")

if __name__ == "__main__":
    try:
        print("开始测试景点推荐系统的协同过滤功能...")

        # 创建测试应用
        app = create_test_app()

        # 添加测试用户
        users = add_test_users(app)

        # 添加浏览历史数据
        add_browse_history(app, users)

        # 运行测试
        run_tests(app, users)

        print("\n测试完成！")
    except Exception as e:
        import traceback
        print(f"\n测试过程中发生错误: {str(e)}")
        traceback.print_exc()
        print("\n请检查数据库连接和用户数据是否正确。")
