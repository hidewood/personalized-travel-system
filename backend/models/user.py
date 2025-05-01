from werkzeug.security import generate_password_hash, check_password_hash
from utils.database import db

# 用户收藏日志关联表
user_favorites = db.Table('user_favorites',
    db.Column('user_id', db.Integer, db.ForeignKey('users.id'), primary_key=True),
    db.Column('journal_id', db.Integer, db.ForeignKey('travel_journals.id'), primary_key=True),
    db.Column('created_at', db.DateTime, default=db.func.current_timestamp())
)

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    avatar = db.Column(db.String(256))  # 头像字段
    tags = db.Column(db.JSON)  # 新增个性标签字段，使用JSON类型存储多个标签
    favorite_journals = db.relationship('TravelJournal', secondary=user_favorites, backref='favorited_by')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

