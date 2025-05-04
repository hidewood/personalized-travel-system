"""
生成地点图片
"""
import os
import sys
import re
import pymysql
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

# 数据库配置
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'hide'),
    'db': os.getenv('DB_NAME', 'study_tour_system'),
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

# 图片保存目录
IMAGE_DIR = 'C:\\4th_semester\\data_structure\\personalized-travel-system\\backend\\uploads\\locations'

def create_image(location_id, name, location_type):
    """创建一个简单的图片"""
    # 图片文件名
    filename = f"{location_id}_{name}.jpg"
    filepath = os.path.join(IMAGE_DIR, filename)
    
    # 确保目录存在
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    # 根据类型选择不同的背景颜色
    if location_type == 0:  # 教育类
        bg_color = (73, 109, 137)  # 蓝色
    else:  # 景点类
        bg_color = (76, 137, 73)  # 绿色
    
    try:
        # 创建一个800x600的图片
        width, height = 800, 600
        image = Image.new('RGB', (width, height), color=bg_color)
        
        # 创建绘图对象
        draw = ImageDraw.Draw(image)
        
        # 添加文字
        try:
            # 尝试加载字体，如果失败则使用默认字体
            font = ImageFont.truetype("arial.ttf", 60)
            small_font = ImageFont.truetype("arial.ttf", 40)
        except IOError:
            font = ImageFont.load_default()
            small_font = ImageFont.load_default()
        
        # 添加地点名称
        text = name
        try:
            # 对于较新版本的Pillow
            text_width, text_height = draw.textbbox((0, 0), text, font=font)[2:4]
        except AttributeError:
            # 对于较旧版本的Pillow
            text_width, text_height = draw.textsize(text, font=font)
        
        position = ((width - text_width) // 2, (height - text_height) // 2 - 50)
        
        # 添加文字阴影
        draw.text((position[0]+2, position[1]+2), text, font=font, fill=(0, 0, 0))
        # 添加文字
        draw.text(position, text, font=font, fill=(255, 255, 255))
        
        # 添加ID
        id_text = f"ID: {location_id}"
        try:
            id_width, id_height = draw.textbbox((0, 0), id_text, font=small_font)[2:4]
        except AttributeError:
            id_width, id_height = draw.textsize(id_text, font=small_font)
        
        id_position = ((width - id_width) // 2, position[1] + text_height + 20)
        
        # 添加ID阴影
        draw.text((id_position[0]+2, id_position[1]+2), id_text, font=small_font, fill=(0, 0, 0))
        # 添加ID
        draw.text(id_position, id_text, font=small_font, fill=(255, 255, 255))
        
        # 保存图片
        image.save(filepath)
        print(f"成功创建图片: {filepath}")
        
        return True
    except Exception as e:
        print(f"创建图片失败: {e}")
        return False

def generate_images():
    """为所有地点生成图片"""
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            # 获取所有地点
            cursor.execute("SELECT location_id, name, type FROM locations")
            locations = cursor.fetchall()
            
            # 为每个地点创建图片
            success_count = 0
            for location in locations:
                location_id = location['location_id']
                name = location['name']
                location_type = location['type']
                
                if create_image(location_id, name, location_type):
                    success_count += 1
            
            print(f"成功创建 {success_count}/{len(locations)} 个地点图片")
    except Exception as e:
        print(f"生成图片时出错: {e}")
    finally:
        conn.close()

def main():
    """主函数"""
    print("开始生成地点图片...")
    
    # 确保图片目录存在
    os.makedirs(IMAGE_DIR, exist_ok=True)
    
    # 生成图片
    generate_images()
    
    print("地点图片生成完成！")

if __name__ == "__main__":
    main()
    input("按任意键继续...")
