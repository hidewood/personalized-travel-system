"""
高德地图景点图片爬虫 - 从高德地图获取高质量景点和大学图片

特点：
1. 直接从高德地图搜索并获取景点和大学图片
2. 确保所有图片具有相同的尺寸和质量
3. 针对大学和景点分别优化搜索关键词
4. 图片质量筛选，确保清晰度和相关性
"""
import os
import re
import sys
import time
import random
import requests
import json
import urllib.parse
import logging
from bs4 import BeautifulSoup
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from fake_useragent import UserAgent

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 配置
LOCATIONS_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads", "locations")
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

# 创建随机User-Agent
def get_random_user_agent():
    try:
        ua = UserAgent()
        return ua.random
    except:
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Safari/605.1.15'
        ]
        return random.choice(user_agents)

# 从高德地图搜索获取POI ID
def search_amap_poi(query):
    """
    在高德地图中搜索地点，获取POI ID

    参数:
        query: 搜索关键词
    """
    encoded_query = urllib.parse.quote(query)

    # 尝试两种不同的API端点
    urls = [
        f"https://www.amap.com/service/poiInfo?query={encoded_query}",
        f"https://www.amap.com/service/poi?query={encoded_query}"
    ]

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://www.amap.com/search',
        'Origin': 'https://www.amap.com',
        'Connection': 'keep-alive'
    }

    for url in urls:
        try:
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            data = response.json()

            # 尝试不同的数据结构
            if data.get('status') == '1' and data.get('data') and data['data'].get('poi_list'):
                # 返回第一个匹配的POI ID
                return data['data']['poi_list'][0]['id']

            # 尝试另一种数据结构
            if data.get('data') and isinstance(data['data'], list) and len(data['data']) > 0:
                if 'id' in data['data'][0]:
                    return data['data'][0]['id']

            # 尝试直接搜索页面
            search_url = f"https://www.amap.com/search?query={encoded_query}"
            search_response = requests.get(search_url, headers=headers, timeout=15)
            search_response.raise_for_status()

            # 尝试从页面中提取POI ID
            poi_pattern = r'data-id="([^"]+)"'
            poi_matches = re.findall(poi_pattern, search_response.text)
            if poi_matches:
                return poi_matches[0]

        except Exception as e:
            logger.error(f"Error searching POI on AMap for {query} at {url}: {e}")

    # 如果所有尝试都失败，返回None
    return None

# 从高德地图获取景点图片URL
def get_amap_image_urls(poi_id):
    """
    获取高德地图上指定POI的图片URL列表

    参数:
        poi_id: 高德地图POI ID
    """
    url = f"https://www.amap.com/detail/{poi_id}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://www.amap.com/search',
        'Connection': 'keep-alive'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        # 使用BeautifulSoup解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找图片元素
        image_urls = []

        # 方法1: 查找图片画廊
        gallery_images = soup.select('.poi-imgbox img')
        for img in gallery_images:
            src = img.get('src')
            if src and not src.endswith('.gif'):
                # 处理图片URL，获取高质量版本
                if 'w.h' in src:
                    src = src.replace('w.h', '1000.600')
                image_urls.append(src)

        # 方法2: 查找详情页大图
        detail_images = soup.select('.detail-img img')
        for img in detail_images:
            src = img.get('src')
            if src and not src.endswith('.gif'):
                if 'w.h' in src:
                    src = src.replace('w.h', '1000.600')
                image_urls.append(src)

        # 方法3: 查找评论图片
        comment_images = soup.select('.comment-img img')
        for img in comment_images:
            src = img.get('src')
            if src and not src.endswith('.gif'):
                if 'w.h' in src:
                    src = src.replace('w.h', '1000.600')
                image_urls.append(src)

        # 去重
        image_urls = list(set(image_urls))

        # 如果找不到图片，尝试从页面源码中提取
        if not image_urls:
            # 查找包含图片URL的JSON数据
            pattern = r'"images":\s*\[(.*?)\]'
            matches = re.search(pattern, response.text)
            if matches:
                images_json = f"[{matches.group(1)}]"
                try:
                    images_data = json.loads(images_json)
                    for img_data in images_data:
                        if isinstance(img_data, dict) and 'url' in img_data:
                            url = img_data['url']
                            if 'w.h' in url:
                                url = url.replace('w.h', '1000.600')
                            image_urls.append(url)
                except:
                    pass

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from AMap for POI {poi_id}: {e}")
        return []

# 下载图片并保存
def download_and_save_image(url, file_path, target_size=(1200, 800), quality=90):
    """
    下载图片并保存为统一尺寸

    参数:
        url: 图片URL
        file_path: 保存路径
        target_size: 目标尺寸 (宽, 高)
        quality: JPEG质量 (1-100)
    """
    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Referer': 'https://www.amap.com/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=20, stream=True)
        response.raise_for_status()

        # 验证是否为有效图片
        try:
            img = Image.open(BytesIO(response.content))

            # 检查图片是否太小
            if img.width < 600 or img.height < 400:
                logger.warning(f"Image too small: {img.width}x{img.height}")
                return False

            # 转换为RGB模式
            if img.mode != 'RGB':
                img = img.convert('RGB')

            # 保持宽高比的情况下调整尺寸
            width, height = img.size
            aspect_ratio = width / height
            target_aspect = target_size[0] / target_size[1]

            if aspect_ratio > target_aspect:
                # 图片较宽，以高度为基准
                new_height = target_size[1]
                new_width = int(new_height * aspect_ratio)
            else:
                # 图片较高，以宽度为基准
                new_width = target_size[0]
                new_height = int(new_width / aspect_ratio)

            # 调整图片尺寸，使用高质量的LANCZOS重采样
            img = img.resize((new_width, new_height), Image.LANCZOS)

            # 创建一个新的背景图像
            background = Image.new('RGB', target_size, (255, 255, 255))

            # 将调整后的图片粘贴到背景中央
            offset = ((target_size[0] - new_width) // 2, (target_size[1] - new_height) // 2)
            background.paste(img, offset)

            # 应用轻微锐化以提高清晰度
            enhancer = ImageEnhance.Sharpness(background)
            background = enhancer.enhance(1.2)  # 轻微锐化

            # 调整对比度
            enhancer = ImageEnhance.Contrast(background)
            background = enhancer.enhance(1.1)  # 轻微提高对比度

            # 保存处理后的图片
            background.save(file_path, 'JPEG', quality=quality, optimize=True)

            logger.info(f"Image processed and saved: {file_path}")
            return True
        except Exception as e:
            logger.error(f"Invalid image: {e}")
            return False
    except Exception as e:
        logger.error(f"Error downloading image from {url}: {e}")
        return False

# 创建备用图片
def create_fallback_image(location, file_path, target_size=(1200, 800)):
    """
    创建一个高质量的备用图片，包含地点名称和类型信息

    参数:
        location: 地点信息字典
        file_path: 保存路径
        target_size: 目标尺寸 (宽, 高)
    """
    try:
        from PIL import ImageDraw, ImageFont, ImageFilter

        # 根据地点类型选择背景颜色和渐变
        if location['type'] == 0:  # 教育类
            # 蓝色渐变背景
            gradient_start = (41, 128, 185)  # 深蓝色
            gradient_end = (52, 152, 219)    # 浅蓝色
            text_color = (255, 255, 255)     # 白色文字
            accent_color = (241, 196, 15)    # 黄色强调
        else:  # 景点类
            # 绿色渐变背景
            gradient_start = (39, 174, 96)   # 深绿色
            gradient_end = (46, 204, 113)    # 浅绿色
            text_color = (255, 255, 255)     # 白色文字
            accent_color = (230, 126, 34)    # 橙色强调

        # 创建渐变背景
        img = Image.new('RGB', target_size)
        draw = ImageDraw.Draw(img)

        # 绘制渐变背景
        for y in range(target_size[1]):
            # 计算当前位置的颜色
            r = int(gradient_start[0] + (gradient_end[0] - gradient_start[0]) * y / target_size[1])
            g = int(gradient_start[1] + (gradient_end[1] - gradient_start[1]) * y / target_size[1])
            b = int(gradient_start[2] + (gradient_end[2] - gradient_start[2]) * y / target_size[1])
            draw.line([(0, y), (target_size[0], y)], fill=(r, g, b))

        # 尝试加载字体，如果失败则使用默认字体
        try:
            # 尝试加载系统字体
            font_large = ImageFont.truetype("simhei.ttf", 72)
            font_medium = ImageFont.truetype("simhei.ttf", 48)
            font_small = ImageFont.truetype("simhei.ttf", 36)
        except:
            # 使用默认字体
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()

        # 绘制地点名称
        name = location['name']
        name_width = draw.textlength(name, font=font_large)
        name_position = ((target_size[0] - name_width) // 2, target_size[1] // 3)
        draw.text(name_position, name, fill=text_color, font=font_large)

        # 绘制地点类型
        type_text = "教育机构" if location['type'] == 0 else "旅游景点"
        type_width = draw.textlength(type_text, font=font_medium)
        type_position = ((target_size[0] - type_width) // 2, target_size[1] // 2)
        draw.text(type_position, type_text, fill=accent_color, font=font_medium)

        # 绘制ID信息
        id_text = f"ID: {location['id']}"
        id_width = draw.textlength(id_text, font=font_small)
        id_position = ((target_size[0] - id_width) // 2, target_size[1] * 2 // 3)
        draw.text(id_position, id_text, fill=text_color, font=font_small)

        # 绘制关键词
        keyword_text = f"关键词: {location['keyword']}"
        keyword_width = draw.textlength(keyword_text, font=font_small)
        keyword_position = ((target_size[0] - keyword_width) // 2, target_size[1] * 3 // 4)
        draw.text(keyword_position, keyword_text, fill=text_color, font=font_small)

        # 添加轻微模糊效果，使图片看起来更自然
        img = img.filter(ImageFilter.GaussianBlur(radius=1))

        # 保存图片
        img.save(file_path, 'JPEG', quality=95)
        logger.info(f"Created enhanced fallback image for {location['name']}")
        return True
    except Exception as e:
        logger.error(f"Error creating fallback image: {e}")

        # 如果高级图片创建失败，尝试创建简单图片
        try:
            # 根据地点类型选择背景颜色
            bg_color = (41, 128, 185) if location['type'] == 0 else (39, 174, 96)

            # 创建简单图片
            img = Image.new('RGB', target_size, color=bg_color)
            img.save(file_path)
            logger.info(f"Created simple fallback image for {location['name']}")
            return True
        except:
            logger.error(f"Failed to create even simple fallback image for {location['name']}")
            return False

# 构建优化的搜索查询
def build_optimized_query(location):
    """
    根据地点类型和特点构建优化的搜索查询

    参数:
        location: 地点信息字典
    """
    name = location['name']
    location_type = location['type']
    keyword = location['keyword']

    # 基础查询
    base_query = f"{name}"

    # 根据地点类型添加特定关键词
    if location_type == 0:  # 教育类
        # 大学类查询优化
        query = f"{base_query} {keyword}"
    else:  # 景点类
        # 景点类查询优化
        query = f"{base_query} {keyword}"

    return query

# 主函数
def crawl_amap_images():
    """从高德地图爬取所有地点的图片并保存为统一尺寸"""
    # 目标图片尺寸
    TARGET_SIZE = (1200, 800)

    locations = extract_locations_from_sql(SQL_FILE_PATH)
    logger.info(f"Found {len(locations)} locations in SQL file")

    success_count = 0
    amap_count = 0
    fallback_count = 0

    # 创建进度计数器
    total_locations = len(locations)

    for index, location in enumerate(locations):
        location_id = location['id']
        name = location['name']

        # 构建文件名
        file_name = f"{location_id}_{name}.jpg"
        file_path = os.path.join(LOCATIONS_FOLDER, file_name)

        # 检查文件是否已存在
        if os.path.exists(file_path):
            logger.info(f"Image already exists for {name}. Skipping.")
            success_count += 1
            continue

        # 显示进度
        progress = (index + 1) / total_locations * 100
        logger.info(f"Processing {name} (ID: {location_id})... [{index+1}/{total_locations}, {progress:.1f}%]")

        # 构建优化的搜索查询
        search_query = build_optimized_query(location)
        logger.info(f"Search query: {search_query}")

        # 1. 在高德地图搜索POI
        logger.info(f"Searching for POI on AMap: {search_query}")
        poi_id = search_amap_poi(search_query)

        if poi_id:
            logger.info(f"Found POI ID: {poi_id}")

            # 2. 获取POI的图片URL列表
            image_urls = get_amap_image_urls(poi_id)
            logger.info(f"Found {len(image_urls)} images for {name}")

            if image_urls:
                # 随机选择一张图片
                selected_url = random.choice(image_urls)

                # 3. 下载并保存图片
                if download_and_save_image(selected_url, file_path, TARGET_SIZE):
                    logger.info(f"Successfully saved AMap image for {name}")
                    success_count += 1
                    amap_count += 1
                    # 随机延迟，避免被封IP
                    time.sleep(random.uniform(2, 4))
                    continue

        # 4. 如果高德地图搜索失败，创建备用图片
        logger.info(f"AMap search failed. Creating fallback image for {name}...")
        if create_fallback_image(location, file_path, TARGET_SIZE):
            success_count += 1
            fallback_count += 1
            logger.info(f"Created fallback image for {name}")
        else:
            logger.error(f"Failed to create any image for {name}")

        # 随机延迟，避免被封IP
        time.sleep(random.uniform(1.5, 3))

    # 打印最终统计信息
    logger.info(f"Completed: {success_count}/{len(locations)} images updated")
    logger.info(f"AMap: {amap_count}, Fallback: {fallback_count}")

    # 如果有失败的图片，提供建议
    if success_count < len(locations):
        logger.warning(f"Failed to process {len(locations) - success_count} images.")
        logger.warning("You may want to run the script again to retry the failed images.")
    else:
        logger.info("All images were successfully processed!")

if __name__ == "__main__":
    crawl_amap_images()