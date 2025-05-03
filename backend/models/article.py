from utils.database import db
import datetime

def get_utc_now():
    """Get current UTC time in a timezone-aware format"""
    return datetime.datetime.now(datetime.timezone.utc)

class Article(db.Model):
    """
    Article model - represents a travel article
    Aligned with Java version's Article model
    """
    __tablename__ = 'articles'
    __table_args__ = {'extend_existing': True}

    article_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.LargeBinary, nullable=False)  # Compressed content
    huffman_codes = db.Column(db.Text, nullable=True)  # Huffman codes for decompression
    location_id = db.Column(db.Integer, db.ForeignKey('locations.location_id'), nullable=True)
    popularity = db.Column(db.Integer, default=0, nullable=True)
    evaluation = db.Column(db.Float, default=0, nullable=True)

    # 新增字段
    image_url = db.Column(db.String(255), nullable=True)  # 图片URL
    video_url = db.Column(db.String(255), nullable=True)  # 视频URL
    created_at = db.Column(db.DateTime, default=get_utc_now)
    updated_at = db.Column(db.DateTime, default=get_utc_now, onupdate=get_utc_now)

    # Define relationships
    user = db.relationship('User', backref='articles')
    location = db.relationship('Location', backref='articles')

    def to_dict(self, include_content=False):
        """Convert article to dictionary"""
        result = {
            'article_id': self.article_id,
            'user_id': self.user_id,
            'title': self.title,
            'location_id': self.location_id,
            'popularity': self.popularity,
            'evaluation': self.evaluation,
            'image_url': self.image_url,
            'video_url': self.video_url,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

        if include_content:
            result['content'] = self.content
            result['huffman_codes'] = self.huffman_codes

        return result

class ArticleScore(db.Model):
    """
    Article score model - represents a user's rating of an article
    """
    __tablename__ = 'article_scores'
    __table_args__ = {'extend_existing': True}

    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), primary_key=True)
    article_id = db.Column(db.Integer, db.ForeignKey('articles.article_id'), primary_key=True)
    score = db.Column(db.Integer, nullable=False, default=0)  # Java版本使用Integer而不是Float

    # 这些字段在数据库中可能不存在，所以我们不自动创建它们
    # 但在代码中仍然可以引用它们
    # created_at = db.Column(db.DateTime, default=get_utc_now)
    # updated_at = db.Column(db.DateTime, default=get_utc_now, onupdate=get_utc_now)

    # Define relationships
    user = db.relationship('User', backref='article_scores')
    article = db.relationship('Article', backref='scores')

    def to_dict(self):
        """Convert article score to dictionary"""
        result = {
            'user_id': self.user_id,
            'article_id': self.article_id,
            'score': self.score
        }

        # 如果存在created_at字段，添加到结果中
        if hasattr(self, 'created_at') and self.created_at:
            result['created_at'] = self.created_at.isoformat()
        else:
            result['created_at'] = None

        # 如果存在updated_at字段，添加到结果中
        if hasattr(self, 'updated_at') and self.updated_at:
            result['updated_at'] = self.updated_at.isoformat()
        else:
            result['updated_at'] = None

        return result


class ArticleFavorite(db.Model):
    """
    Article favorite model - represents a user's favorite article
    """
    __tablename__ = 'article_favorites'
    __table_args__ = {'extend_existing': True}

    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), primary_key=True)
    article_id = db.Column(db.Integer, db.ForeignKey('articles.article_id'), primary_key=True)
    created_at = db.Column(db.DateTime, default=get_utc_now)

    # Define relationships
    user = db.relationship('User', backref='article_favorites')
    article = db.relationship('Article', backref='favorites')

    def to_dict(self):
        """Convert article favorite to dictionary"""
        return {
            'user_id': self.user_id,
            'article_id': self.article_id,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

