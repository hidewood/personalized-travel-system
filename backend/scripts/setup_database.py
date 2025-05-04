"""
设置数据库脚本
"""
import os
import sys
import subprocess
import pymysql
from dotenv import load_dotenv
from update_locations import create_default_image, update_locations

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

# 数据库配置
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'hide'),
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

# SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 
                            'src', 'main', 'resources', 'database', 'study_tour_system.sql')

def create_database():
    """创建数据库（如果不存在）"""
    print("创建数据库（如果不存在）...")
    conn = pymysql.connect(
        host=DB_CONFIG['host'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        charset=DB_CONFIG['charset']
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS study_tour_system DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
        conn.commit()
        print("数据库创建成功！")
    except Exception as e:
        print(f"创建数据库时出错: {e}")
    finally:
        conn.close()

def execute_sql_file():
    """执行SQL文件"""
    print(f"执行SQL文件: {SQL_FILE_PATH}")
    try:
        # 使用MySQL命令行执行SQL文件
        mysql_cmd = f'mysql -u{DB_CONFIG["user"]} -p{DB_CONFIG["password"]} study_tour_system < "{SQL_FILE_PATH}"'
        subprocess.run(mysql_cmd, shell=True, check=True)
        print("SQL文件执行成功！")
    except subprocess.CalledProcessError as e:
        print(f"执行SQL文件时出错: {e}")
        
        # 尝试使用Python读取SQL文件并执行
        try:
            print("尝试使用Python执行SQL文件...")
            conn = pymysql.connect(
                host=DB_CONFIG['host'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                db='study_tour_system',
                charset=DB_CONFIG['charset']
            )
            
            with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
                sql_content = f.read()
                
            # 分割SQL语句
            sql_statements = sql_content.split(';')
            
            with conn.cursor() as cursor:
                for statement in sql_statements:
                    if statement.strip():
                        try:
                            cursor.execute(statement)
                        except Exception as e:
                            print(f"执行SQL语句时出错: {e}")
                            print(f"SQL语句: {statement[:100]}...")
            
            conn.commit()
            print("使用Python执行SQL文件成功！")
        except Exception as e:
            print(f"使用Python执行SQL文件时出错: {e}")

def main():
    """主函数"""
    print("开始设置数据库...")
    
    # 创建数据库
    create_database()
    
    # 执行SQL文件
    execute_sql_file()
    
    # 检查默认图片是否存在，如果不存在则创建
    DEFAULT_IMAGE_PATH = 'C:\\4th_semester\\data_structure\\personalized-travel-system\\backend\\uploads\\locations\\default_location.jpg'
    if not os.path.exists(DEFAULT_IMAGE_PATH):
        create_default_image()
    else:
        print(f"默认图片已存在: {DEFAULT_IMAGE_PATH}")
    
    # 更新地点数据
    update_locations()
    
    print("数据库设置完成！")

if __name__ == "__main__":
    main()
    input("按任意键继续...")
