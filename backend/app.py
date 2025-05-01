from flask import Flask
from flask_cors import CORS
from config import Config  # 使用相对导入
from utils.database import db
from routes.auth import auth_bp
from routes.journal import journal_bp
from routes.user import user_bp  # 新增
from flask_migrate import Migrate

# 新增蓝图注册
from routes.ai_generator import ai_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # 文件上传配置
    app.config['UPLOAD_FOLDER'] = 'uploads'
    app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB限制
    
    # 增强CORS配置
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:8080"],
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # 初始化数据库
    db.init_app(app)
    migrate = Migrate(app, db)  # 确保这行在db.init_app(app)之后
    
    with app.app_context():
        db.create_all()
    
    # 注册蓝图
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(journal_bp, url_prefix='/api/journals')
    app.register_blueprint(user_bp, url_prefix='/api/user')  # 新增
    app.register_blueprint(ai_bp, url_prefix='/api/ai')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
