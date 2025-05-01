from flask import Blueprint, request, jsonify
from models.user import User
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