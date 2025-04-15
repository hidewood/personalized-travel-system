import os
import pymysql
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

# 导入数据库实例
from models import db

# 导入蓝图注册函数
from routes import register_blueprints

# 导入配置
from config import config

def create_database():
    """创建数据库（如果不存在）"""
    try:
        # 从配置中获取数据库连接信息
        db_uri = config['development'].SQLALCHEMY_DATABASE_URI
        # 解析数据库名称
        db_name = db_uri.split('/')[-1]
        # 创建连接（不指定数据库）
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='123456',
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            # 创建数据库
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        
        connection.commit()
        connection.close()
        print(f"数据库 {db_name} 创建成功或已存在")
    except Exception as e:
        print(f"创建数据库时出错: {str(e)}")
        raise

def create_app(config_name=None):
    """创建Flask应用实例"""
    app = Flask(__name__)
    
    # 配置应用
    if config_name is None:
        config_name = os.environ.get('FLASK_CONFIG', 'development')
    
    # 从config.py加载配置
    app.config.from_object(config[config_name])
    
    # 配置跨域资源共享(CORS)
    CORS(app, resources={r"/*": {"origins": "*"}})
    
    # 创建数据库
    create_database()
    
    # 初始化数据库
    db.init_app(app)
    
    # 创建数据库表
    with app.app_context():
        db.create_all()
    
    # 初始化JWT认证
    jwt = JWTManager(app)
    
    # 注册所有蓝图
    register_blueprints(app)
    
    # 添加健康检查端点
    @app.route('/health')
    def health_check():
        return jsonify({
            'status': 'ok',
            'message': '个性化旅游推荐系统API服务正常运行'
        })
    
    return app

# 创建应用实例
app = create_app()

if __name__ == '__main__':
    # 配置应用运行参数
    app.run(
        host=os.environ.get('FLASK_HOST', '0.0.0.0'),
        port=int(os.environ.get('FLASK_PORT', 5000)),
        debug=os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    )