import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from config import Config  # 使用相对导入
from utils.database import db
from routes.auth import auth_bp
from routes.user import user_bp
from flask_migrate import Migrate
from utils.response import server_error
import os
# 蓝图注册
from routes.ai_generator import ai_bp
from routes.location import location_bp
from routes.path import path_bp
from routes.article import article_bp
from routes.article_score import article_score_bp
from routes.upload import upload_bp
from routes.favorites import favorites_bp
from routes.location_favorites import location_favorites_bp
from routes.recommend import recommend_bp
from routes.advanced_recommend import advanced_recommend_bp
from routes.location_rating import location_rating_bp
from routes.location_favorite import location_favorite_bp
from routes.article_comment import article_comment_bp
from routes.article_like import article_like_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
    # 文件上传配置
    # app.config['UPLOAD_FOLDER'] = 'uploads'
    # app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB限制
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    # 增强CORS配置
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:8080"],
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type", "Authorization"],
            "supports_credentials":True,
        }
    })

    # 初始化数据库
    db.init_app(app)
    migrate = Migrate(app, db)  # 确保这行在db.init_app(app)之后

    with app.app_context():
        db.create_all()

    # 注册蓝图
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/user')
    app.register_blueprint(ai_bp, url_prefix='/api/ai')
    app.register_blueprint(location_bp, url_prefix='/api/locations')
    app.register_blueprint(path_bp, url_prefix='/api/path')
    app.register_blueprint(article_bp, url_prefix='/api/articles')
    app.register_blueprint(article_score_bp, url_prefix='/api/article_score')
    app.register_blueprint(upload_bp, url_prefix='/api/upload')
    # 注册收藏相关蓝图
    app.register_blueprint(favorites_bp, url_prefix='/api/favorites')
    app.register_blueprint(location_favorites_bp, url_prefix='/api/location-favorites')
    app.register_blueprint(recommend_bp, url_prefix='/api/recommend')
    app.register_blueprint(advanced_recommend_bp, url_prefix='/api/advanced-recommend')
    app.register_blueprint(location_rating_bp, url_prefix='/api/locations')
    app.register_blueprint(location_favorite_bp, url_prefix='/api/location_favorite')
    app.register_blueprint(article_comment_bp, url_prefix='/api/article_comment')
    app.register_blueprint(article_like_bp, url_prefix='/api/article_like')

    @app.route('/uploads/<path:filename>')
    def serve_uploaded_file(filename):
     return send_from_directory(app.config['UPLOAD_FOLDER'], filename)
    # 注册全局错误处理器
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'code': 404,
            'message': 'Resource not found',
            'data': None
        }), 404

    @app.errorhandler(500)
    def internal_error(error):
        return server_error('Internal server error')

    @app.errorhandler(Exception)
    def handle_exception(error):
        return server_error(str(error))

    # 添加静态文件路由
    @app.route('/static/<path:filename>')
    def serve_static(filename):
        return send_from_directory(os.path.join(app.root_path, 'static'), filename)

    # 添加上传文件路由
    @app.route('/uploads/<path:filename>')
    def serve_uploads(filename):
        return send_from_directory(os.path.join(app.root_path, 'uploads'), filename)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
