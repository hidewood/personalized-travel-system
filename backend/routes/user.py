from flask import Blueprint, request, jsonify
from models.user import User, user_favorites
from utils.database import db
from werkzeug.security import generate_password_hash
import os
from datetime import datetime

user_bp = Blueprint('user', __name__)

# 更新用户头像
@user_bp.route('/avatar', methods=['POST'])
def update_avatar():
    user_id = request.form.get('user_id')
    avatar_file = request.files.get('avatar')
    
    if not user_id or not avatar_file:
        return jsonify({'error': 'Missing user_id or avatar file'}), 400
    
    # 保存头像文件
    filename = f"avatar_{user_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.{avatar_file.filename.split('.')[-1]}"
    save_path = os.path.join('uploads/avatars', filename)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    avatar_file.save(save_path)
    
    # 更新数据库
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    user.avatar = f'/static/avatars/{filename}'
    db.session.commit()
    
    return jsonify({
        'message': 'Avatar updated successfully',
        'avatar_url': f'/static/avatars/{filename}'
    }), 200

# 更新用户名
@user_bp.route('/username', methods=['PUT'])
def update_username():
    data = request.get_json()
    user_id = data.get('user_id')
    new_username = data.get('new_username')
    password = data.get('password')
    
    if not all([user_id, new_username, password]):
        return jsonify({'error': 'Missing required fields'}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    if not user.check_password(password):
        return jsonify({'error': 'Invalid password'}), 401
    
    # 检查用户名是否已存在
    if User.query.filter(User.username == new_username, User.id != user_id).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    user.username = new_username
    db.session.commit()
    
    return jsonify({'message': 'Username updated successfully'}), 200

# 获取用户信息
@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user_info(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'avatar': user.avatar
    }), 200

# 获取用户收藏的日志
@user_bp.route('/<int:user_id>/favorites', methods=['GET'])
def get_user_favorites(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    favorites = [{
        'id': journal.id,
        'title': journal.title,
        'location': journal.location,
        'created_at': journal.created_at.isoformat(),
        'images': journal.images,
        'average_rating': journal.average_rating
    } for journal in user.favorite_journals]
    
    return jsonify(favorites), 200

# 收藏日志
@user_bp.route('/favorites', methods=['POST'])
def add_favorite_journal():
    data = request.get_json()
    user_id = data.get('user_id')
    journal_id = data.get('journal_id')
    
    if not user_id or not journal_id:
        return jsonify({'error': 'Missing user_id or journal_id'}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
        
    # 检查是否已收藏
    if any(journal.id == journal_id for journal in user.favorite_journals):
        return jsonify({'error': 'Journal already favorited'}), 400
    
    # 添加收藏关系
    stmt = user_favorites.insert().values(user_id=user_id, journal_id=journal_id)
    db.session.execute(stmt)
    db.session.commit()
    
    return jsonify({'message': 'Journal added to favorites successfully'}), 201

# 取消收藏日志
@user_bp.route('/favorites', methods=['DELETE'])
def remove_favorite_journal():
    data = request.get_json()
    user_id = data.get('user_id')
    journal_id = data.get('journal_id')
    
    if not user_id or not journal_id:
        return jsonify({'error': 'Missing user_id or journal_id'}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
        
    # 检查是否已收藏
    if not any(journal.id == journal_id for journal in user.favorite_journals):
        return jsonify({'error': 'Journal not in favorites'}), 400
    
    # 删除收藏关系
    stmt = user_favorites.delete().where(
        user_favorites.c.user_id == user_id,
        user_favorites.c.journal_id == journal_id
    )
    db.session.execute(stmt)
    db.session.commit()
    
    return jsonify({'message': 'Journal removed from favorites successfully'}), 200