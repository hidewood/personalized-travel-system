from datetime import datetime
from utils.database import db

class TravelJournal(db.Model):
    __tablename__ = 'travel_journals'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    images = db.Column(db.JSON)  # 存储图片路径数组
    videos = db.Column(db.JSON)  # 存储视频路径数组
    average_rating = db.Column(db.Float, default=0)
    total_raters = db.Column(db.Integer, default=0)
    raters = db.Column(db.JSON, default=list)  # 存储已评分用户ID列表
    views = db.Column(db.Integer, default=0)
    compressed_content = db.Column(db.LargeBinary)
    comments = db.relationship('Comment', backref='journal', lazy='dynamic')