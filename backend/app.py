from flask import Flask
from flask_cors import CORS
from config import Config        # 导入配置
from utils.database import db    # 导入数据库实例
from routes.auth import auth_bp  # 导入路由蓝图

# 创建Flask应用实例
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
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
    
    
    with app.app_context():
        db.create_all()
    
    # 注册路由
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)