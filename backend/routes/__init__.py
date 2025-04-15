# 导入所有蓝图
from flask import Blueprint
from flask import Flask

# 导入所有路由模块
from .auth import auth_bp

def register_blueprints(app: Flask):
    
    # 注册认证蓝图
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    return app