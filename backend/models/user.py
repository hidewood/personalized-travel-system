from flask_bcrypt import generate_password_hash, check_password_hash
from datetime import datetime
from . import db

class User(db.Model):
    """用户模型类
    包含用户基本信息和偏好设置
    """
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(128), nullable=False)
    
    
    def __init__(self, username, email, password, **kwargs):
        self.username = username
        self.email = email
        self.set_password(password)
        
        # 处理其他可选参数
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def set_password(self, password):
        """设置密码哈希"""
        self.password_hash = generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """将用户信息转换为字典，用于API响应"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email
            
        }
    
    def __repr__(self):
        return f'<User {self.username}>'