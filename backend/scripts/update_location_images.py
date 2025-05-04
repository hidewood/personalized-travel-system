"""
更新地点图片脚本 - 使用Unsplash API和DeepSeek API获取真实景点图片
"""
import os
import requests
import json
import time
import re
from PIL import Image
from io import BytesIO
import shutil
from dotenv import load_dotenv
import sys
import random

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

# 配置
LOCATIONS_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads", "locations")
UNSPLASH_API_KEY = os.getenv("UNSPLASH_API_KEY")  # 从.env文件加载
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")  # 从.env文件加载
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")  # 从.env文件加载
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 
                            'src', 'main', 'resources', 'database', 'study_tour_system.sql')

# 确保目录存在
os.makedirs(LOCATIONS_FOLDER, exist_ok=True)

# 从SQL文件中提取地点信息
def extract_locations_from_sql(sql_file):
    locations = []
    with open(sql_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # 使用正则表达式提取地点信息
    pattern = r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`.*?\) VALUES \((\d+), '([^']+)', (\d+), '([^']+)'"
    matches = re.finditer(pattern, content)
    
    for match in matches:
        location_id = int(match.group(1))
        name = match.group(2)
        location_type = int(match.group(3))
        keyword = match.group(4)
        locations.append({
            'id': location_id,
            'name': name,
            'type': location_type,
            'keyword': keyword
        })
    
    return locations

# 使用Unsplash API搜索图片
def search_unsplash_image(query):
    if not UNSPLASH_API_KEY:
        print("Unsplash API key not found. Skipping Unsplash search.")
        return None
        
    url = f"https://api.unsplash.com/search/photos?query={query}&per_page=1"
    headers = {
        "Authorization": f"Client-ID {UNSPLASH_API_KEY}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        if response.status_code == 200 and data.get('results') and len(data['results']) > 0:
            image_url = data['results'][0]['urls']['regular']
            return image_url
        return None
    except Exception as e:
        print(f"Error searching Unsplash for {query}: {e}")
        return None

# 使用Pexels API搜索图片
def search_pexels_image(query):
    if not PEXELS_API_KEY:
        print("Pexels API key not found. Skipping Pexels search.")
        return None
        
    url = f"https://api.pexels.com/v1/search?query={query}&per_page=1"
    headers = {
        "Authorization": PEXELS_API_KEY
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        if response.status_code == 200 and data.get('photos') and len(data['photos']) > 0:
            image_url = data['photos'][0]['src']['large']
            return image_url
        return None
    except Exception as e:
        print(f"Error searching Pexels for {query}: {e}")
        return None

# 使用DeepSeek API生成图片
def generate_deepseek_image(prompt):
    if not DEEPSEEK_API_KEY:
        print("DeepSeek API key not found. Skipping DeepSeek generation.")
        return None
        
    url = "https://api.deepseek.com/v1/images/generations"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    
    data = {
        "prompt": f"A high quality photograph of {prompt}, realistic, detailed",
        "n": 1,
        "size": "1024x1024"
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()
        
        if 'data' in result and result['data']:
            image_url = result['data'][0]['url']
            return image_url
        return None
    except Exception as e:
        print(f"Error generating image with DeepSeek for {prompt}: {e}")
        return None

# 创建备用图片（如果API都失败）
def create_fallback_image(location, file_path):
    """创建一个带有地点名称的简单图片"""
    try:
        # 根据地点类型选择背景颜色
        bg_color = (0, 100, 200) if location['type'] == 0 else (0, 150, 50)  # 蓝色为教育类，绿色为景点类
        
        # 创建图片
        img = Image.new('RGB', (800, 600), color=bg_color)
        
        # 保存图片
        img.save(file_path)
        print(f"Created fallback image for {location['name']}")
        return True
    except Exception as e:
        print(f"Error creating fallback image: {e}")
        return False

# 下载图片并保存
def download_and_save_image(url, file_path):
    try:
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(file_path, 'wb') as f:
                shutil.copyfileobj(response.raw, f)
            
            # 验证图片是否有效
            try:
                img = Image.open(file_path)
                img.verify()
                return True
            except:
                print(f"Downloaded file is not a valid image. Removing.")
                os.remove(file_path)
                return False
        return False
    except Exception as e:
        print(f"Error downloading image from {url}: {e}")
        return False

# 主函数
def update_location_images():
    locations = extract_locations_from_sql(SQL_FILE_PATH)
    print(f"Found {len(locations)} locations in SQL file")
    
    success_count = 0
    unsplash_count = 0
    pexels_count = 0
    deepseek_count = 0
    fallback_count = 0
    
    for location in locations:
        location_id = location['id']
        name = location['name']
        location_type = location['type']
        keyword = location['keyword']
        
        # 构建文件名
        file_name = f"{location_id}_{name}.jpg"
        file_path = os.path.join(LOCATIONS_FOLDER, file_name)
        
        # 检查文件是否已存在
        if os.path.exists(file_path):
            print(f"Image already exists for {name}. Skipping.")
            success_count += 1
            continue
        
        print(f"Processing {name} (ID: {location_id})...")
        
        # 构建搜索查询
        search_query = f"{name} {keyword}"
        if location_type == 0:  # 教育类
            search_query += " university campus"
        else:  # 景点类
            search_query += " tourist attraction landmark"
        
        # 首先尝试Unsplash
        image_url = search_unsplash_image(search_query)
        
        if image_url:
            print(f"Found image on Unsplash for {name}")
            if download_and_save_image(image_url, file_path):
                print(f"Successfully saved image for {name}")
                success_count += 1
                unsplash_count += 1
                continue
        
        # 如果Unsplash失败，尝试Pexels
        image_url = search_pexels_image(search_query)
        
        if image_url:
            print(f"Found image on Pexels for {name}")
            if download_and_save_image(image_url, file_path):
                print(f"Successfully saved image for {name}")
                success_count += 1
                pexels_count += 1
                continue
        
        # 如果Pexels失败，尝试DeepSeek
        prompt = f"{name}, {'scenic spot, tourist attraction' if location_type == 1 else 'university campus, education institution'}, {keyword}"
        image_url = generate_deepseek_image(prompt)
        
        if image_url:
            print(f"Generated image with DeepSeek for {name}")
            if download_and_save_image(image_url, file_path):
                print(f"Successfully saved generated image for {name}")
                success_count += 1
                deepseek_count += 1
                continue
        
        # 如果所有API都失败，创建备用图片
        if create_fallback_image(location, file_path):
            success_count += 1
            fallback_count += 1
        else:
            print(f"Failed to create any image for {name}")
        
        # 避免API限制
        time.sleep(random.uniform(0.5, 1.5))
    
    print(f"Completed: {success_count}/{len(locations)} images updated")
    print(f"Unsplash: {unsplash_count}, Pexels: {pexels_count}, DeepSeek: {deepseek_count}, Fallback: {fallback_count}")

if __name__ == "__main__":
    update_location_images()
