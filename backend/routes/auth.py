from flask import Blueprint, request, jsonify
from models.user import User
from utils.database import db
from werkzeug.security import generate_password_hash
import time

auth_bp = Blueprint('auth', __name__)

# 注册新用户
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    try:
        # 修改为前端注册表单字段
        # 缺少用户名或者邮箱
        if not data or not data.get('username') or not data.get('password') or not data.get('email'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # 用户名已经存在
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        # 邮箱已经存在
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # 添加密码确认逻辑
        if data.get('password') != data.get('confirmPassword'):
            return jsonify({'error': 'Passwords do not match'}), 400
        
        # 否则添加用户
        user = User(username=data['username'], email=data['email'])
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        # 返回包含token的响应
        token = f"user-{user.id}-{int(time.time())}"
        return jsonify({
            'message': 'User registered successfully',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            },
            'token': token
        }), 201
        
    except Exception as e:
        print('注册错误:', str(e))  # 后端日志
        return jsonify({'error': str(e)}), 400

# 登录
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Missing email or password'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401
    
    # 生成简单token (实际项目应使用JWT)
    token = f"user-{user.id}-{int(time.time())}"
    
    return jsonify({
        'message': 'Login successful',
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email
        },
        'token': token
    }), 200

