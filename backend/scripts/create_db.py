"""
Create database and import SQL file
"""
import os
import pymysql

# 数据库配置
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'hide',  # 替换为您的实际密码
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

def create_database():
    """创建数据库"""
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            cursor.execute("DROP DATABASE IF EXISTS study_tour_system")
            cursor.execute("CREATE DATABASE IF NOT EXISTS study_tour_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print("数据库 study_tour_system 创建成功")
        conn.commit()
    finally:
        conn.close()

def import_sql_file():
    """导入SQL文件"""
    # 连接到新创建的数据库
    conn = pymysql.connect(
        **DB_CONFIG,
        db='study_tour_system'
    )

    try:
        # 获取SQL文件的绝对路径
        sql_file_path = os.path.abspath("../src/main/resources/database/study_tour_system.sql")

        # 读取SQL文件内容
        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_content = f.read()

        # 按分号分割SQL语句
        sql_commands = sql_content.split(';')

        with conn.cursor() as cursor:
            # 执行每条SQL语句
            for command in sql_commands:
                command = command.strip()
                if command:
                    try:
                        cursor.execute(command)
                    except Exception as e:
                        print(f"执行SQL语句时出错: {e}")
                        print(f"问题SQL: {command}")

            print(f"SQL文件 {sql_file_path} 导入成功")

        conn.commit()
    except Exception as e:
        print(f"导入SQL文件时出错: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_database()
    import_sql_file()
