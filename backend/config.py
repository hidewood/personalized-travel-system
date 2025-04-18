import os
from dotenv import load_dotenv

# 从.env加载环境变量
load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY') or 'your-secret-key-here'
    # 修改为实际的数据库连接信息
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL') or 'mysql+pymysql://root:yourpassword@localhost/travel_system'
    SQLALCHEMY_TRACK_MODIFICATIONS = False