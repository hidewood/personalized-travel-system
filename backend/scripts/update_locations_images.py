"""
更新地点数据，为现有地点添加默认图片和描述
"""
import os
import sys
import pymysql
from dotenv import load_dotenv
import shutil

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

# 默认图片路径
DEFAULT_IMAGE_PATH = 'C:\\4th_semester\\data_structure\\personalized-travel-system\\backend\\uploads\\locations\\default_location.jpg'
DEFAULT_IMAGE_URL = '/uploads/locations/default_location.jpg'

# 地点类型对应的描述
LOCATION_DESCRIPTIONS = {
    0: "这是一所历史悠久的高等学府，拥有优美的校园环境和丰富的学术资源。",  # 教育类
    1: "这是一处著名的文化景点，吸引了众多游客前来参观和体验。"  # 景点类
}

def check_default_image():
    """检查默认图片是否存在，如果不存在则创建一个简单的默认图片"""
    if not os.path.exists(DEFAULT_IMAGE_PATH):
        print(f"默认图片不存在，将创建一个简单的默认图片: {DEFAULT_IMAGE_PATH}")
        
        # 确保目录存在
        os.makedirs(os.path.dirname(DEFAULT_IMAGE_PATH), exist_ok=True)
        
        try:
            # 尝试使用PIL创建一个简单的图片
            from PIL import Image, ImageDraw, ImageFont
            
            # 创建一个800x600的图片
            width, height = 800, 600
            image = Image.new('RGB', (width, height), color=(73, 109, 137))
            
            # 创建绘图对象
            draw = ImageDraw.Draw(image)
            
            # 添加文字
            try:
                # 尝试加载字体，如果失败则使用默认字体
                font = ImageFont.truetype("arial.ttf", 60)
            except IOError:
                font = ImageFont.load_default()
            
            text = "Default Location Image"
            text_width, text_height = draw.textsize(text, font=font)
            position = ((width - text_width) // 2, (height - text_height) // 2)
            
            # 添加文字阴影
            draw.text((position[0]+2, position[1]+2), text, font=font, fill=(0, 0, 0))
            # 添加文字
            draw.text(position, text, font=font, fill=(255, 255, 255))
            
            # 保存图片
            image.save(DEFAULT_IMAGE_PATH)
            print(f"成功创建默认图片: {DEFAULT_IMAGE_PATH}")
        except Exception as e:
            print(f"创建默认图片失败: {e}")
            
            # 如果PIL不可用，创建一个空文件
            with open(DEFAULT_IMAGE_PATH, 'wb') as f:
                f.write(b'')
            print(f"创建了一个空的默认图片文件: {DEFAULT_IMAGE_PATH}")

def update_locations():
    """更新地点数据，为现有地点添加默认图片和描述"""
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            # 检查locations表是否有image_url和description列
            cursor.execute("SHOW COLUMNS FROM locations LIKE 'image_url'")
            has_image_url = cursor.fetchone() is not None
            
            cursor.execute("SHOW COLUMNS FROM locations LIKE 'description'")
            has_description = cursor.fetchone() is not None
            
            # 如果列不存在，添加它们
            if not has_image_url:
                print("添加image_url列到locations表")
                cursor.execute("ALTER TABLE locations ADD COLUMN image_url VARCHAR(255) DEFAULT '/uploads/locations/default_location.jpg'")
            
            if not has_description:
                print("添加description列到locations表")
                cursor.execute("ALTER TABLE locations ADD COLUMN description TEXT")
            
            # 获取所有地点
            cursor.execute("SELECT location_id, name, type, image_url, description FROM locations")
            locations = cursor.fetchall()
            
            # 更新每个地点的图片和描述
            updated_count = 0
            for location in locations:
                location_id = location['location_id']
                location_type = location['type']
                current_image_url = location['image_url']
                current_description = location['description']
                
                # 如果图片URL为空或描述为空，更新它们
                if current_image_url is None or current_description is None:
                    # 获取对应类型的描述
                    description = LOCATION_DESCRIPTIONS.get(location_type, LOCATION_DESCRIPTIONS[0])
                    
                    # 更新数据库
                    cursor.execute(
                        "UPDATE locations SET image_url = %s, description = %s WHERE location_id = %s",
                        (DEFAULT_IMAGE_URL, description, location_id)
                    )
                    updated_count += 1
            
            conn.commit()
            print(f"成功更新 {updated_count} 个地点的图片和描述")
    except Exception as e:
        print(f"更新地点数据时出错: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    check_default_image()
    update_locations()
