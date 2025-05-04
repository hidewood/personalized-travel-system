"""
爬取景点图片脚本 - 从搜索引擎获取高质量景点和大学图片

特点：
1. 针对大学和景点分别优化搜索关键词
2. 确保所有图片具有相同的尺寸和质量
3. 多个搜索引擎结合，提高图片获取成功率
4. 图片质量筛选，确保清晰度和相关性
"""
import os
import re
import sys
import time
import random
import requests
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO
import json
import urllib.parse
import logging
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
            'Mozilla/5.0 (iPhone; CPU iPhone OS 12_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148',
            'Mozilla/5.0 (Linux; Android 11; SM-G960U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.72 Mobile Safari/537.36'
        ]
        return random.choice(user_agents)

# 从百度图片搜索获取图片URL
def get_baidu_image_url(query, min_width=1200, min_height=800, aspect_ratio_range=(0.75, 1.5)):
    """
    获取百度图片搜索结果

    参数:
        query: 搜索关键词
        min_width: 最小宽度
        min_height: 最小高度
        aspect_ratio_range: 宽高比范围，(最小比例, 最大比例)
    """
    encoded_query = urllib.parse.quote(query)
    # 添加高清参数
    url = f"https://image.baidu.com/search/index?tn=baiduimage&word={encoded_query}&pn=0&rn=30&ie=utf-8&oe=utf-8&cl=2&lm=-1&fr=ala&se=1&width>={min_width}&height>={min_height}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2',
        'Referer': 'https://www.baidu.com/',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        # 提取图片URL和尺寸信息
        pattern = r'"thumbURL":"(.*?)".*?"width":(\d+).*?"height":(\d+).*?"fromPageTitle":"([^"]*)"'
        matches = re.findall(pattern, response.text)

        if not matches:
            # 尝试另一种模式
            pattern = r'"thumbURL":"(.*?)".*?"width":(\d+).*?"height":(\d+)'
            matches = re.findall(pattern, response.text)
            if matches:
                matches = [(url, width, height, "") for url, width, height in matches]

        # 过滤尺寸符合要求的图片
        valid_images = []
        for url, width, height, title in matches:
            width, height = int(width), int(height)
            if width >= min_width and height >= min_height:
                aspect_ratio = width / height
                if aspect_ratio_range[0] <= aspect_ratio <= aspect_ratio_range[1]:
                    # 计算图片质量分数 (基于尺寸和标题相关性)
                    size_score = min(1.0, (width * height) / (1920 * 1080))
                    title_score = 0.5  # 默认分数
                    if title and any(keyword in title for keyword in query.split()):
                        title_score = 1.0

                    quality_score = (size_score * 0.7) + (title_score * 0.3)
                    valid_images.append((url.replace('\\', ''), width, height, quality_score))

        # 按质量分数排序
        valid_images.sort(key=lambda x: x[3], reverse=True)

        if valid_images:
            # 从前5张高质量图片中随机选择一张
            top_images = valid_images[:5] if len(valid_images) >= 5 else valid_images
            selected = random.choice(top_images)
            logger.info(f"Selected Baidu image: {selected[1]}x{selected[2]}, score: {selected[3]:.2f}")
            return selected[0]

        # 如果没有符合要求的图片，尝试放宽条件
        if matches:
            logger.info("No optimal images found, using first available image")
            return matches[0][0].replace('\\', '')

        return None
    except Exception as e:
        logger.error(f"Error fetching image from Baidu for {query}: {e}")
        return None

# 从必应图片搜索获取图片URL
def get_bing_image_url(query, min_width=1200, min_height=800):
    """
    获取必应图片搜索结果

    参数:
        query: 搜索关键词
        min_width: 最小宽度
        min_height: 最小高度
    """
    encoded_query = urllib.parse.quote(query)
    # 添加高质量筛选参数
    url = f"https://www.bing.com/images/search?q={encoded_query}&qft=+filterui:imagesize-large+filterui:photo-photo&form=IRFLTR&first=1"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
        'Referer': 'https://www.bing.com/',
        'Cache-Control': 'no-cache'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # 尝试获取带有尺寸信息的图片元素
        image_data = []

        # 方法1: 查找包含尺寸信息的元素
        for img in soup.select('.mimg'):
            src = img.get('src') or img.get('data-src')
            if not src:
                continue

            # 尝试从父元素获取尺寸信息
            parent = img.parent
            if parent:
                size_text = parent.select_one('.nowrap')
                if size_text and 'x' in size_text.text:
                    try:
                        width_str, height_str = size_text.text.split('x')
                        width = int(''.join(c for c in width_str if c.isdigit()))
                        height = int(''.join(c for c in height_str if c.isdigit()))

                        if width >= min_width and height >= min_height:
                            # 计算质量分数
                            quality_score = min(1.0, (width * height) / (1920 * 1080))
                            image_data.append((src, width, height, quality_score))
                    except:
                        pass

        # 如果找到了带尺寸的图片，按质量排序并选择
        if image_data:
            image_data.sort(key=lambda x: x[3], reverse=True)
            top_images = image_data[:5] if len(image_data) >= 5 else image_data
            selected = random.choice(top_images)
            logger.info(f"Selected Bing image: {selected[1]}x{selected[2]}, score: {selected[3]:.2f}")
            return selected[0]

        # 方法2: 如果没有找到带尺寸的图片，使用常规方法
        image_elements = soup.select('.mimg')
        if image_elements:
            # 优先选择更大的图片 (通常排在前面的是更高质量的)
            candidates = []
            for img in image_elements[:10]:  # 考虑前10张图片
                src = img.get('src') or img.get('data-src')
                if src:
                    candidates.append(src)

            if candidates:
                selected = random.choice(candidates[:5] if len(candidates) >= 5 else candidates)
                logger.info(f"Selected Bing image without size info")
                return selected

        return None
    except Exception as e:
        logger.error(f"Error fetching image from Bing for {query}: {e}")
        return None

# 从搜狗图片搜索获取图片URL
def get_sogou_image_url(query, min_width=1200, min_height=800):
    """
    获取搜狗图片搜索结果

    参数:
        query: 搜索关键词
        min_width: 最小宽度
        min_height: 最小高度
    """
    encoded_query = urllib.parse.quote(query)
    # 添加高清筛选参数
    url = f"https://pic.sogou.com/pics?query={encoded_query}&mode=1&start=0&reqType=ajax&reqFrom=result&tn=0&filter=2"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
        'Referer': 'https://www.sogou.com/',
        'Cache-Control': 'no-cache'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        # 提取图片URL和尺寸信息
        pattern = r'thumbUrl":"(.*?)".*?width":(\d+).*?height":(\d+)'
        matches = re.findall(pattern, response.text)

        if not matches:
            # 尝试另一种模式
            pattern = r'thumbUrl":"(.*?)"'
            simple_matches = re.findall(pattern, response.text)
            if simple_matches:
                logger.info(f"Found {len(simple_matches)} Sogou images without size info")
                # 随机选择一张图片
                return random.choice(simple_matches[:5] if len(simple_matches) > 5 else simple_matches).replace('\\', '')

        # 过滤尺寸符合要求的图片
        valid_images = []
        for url, width, height in matches:
            width, height = int(width), int(height)
            if width >= min_width and height >= min_height:
                # 计算质量分数 (基于尺寸)
                quality_score = min(1.0, (width * height) / (1920 * 1080))
                valid_images.append((url.replace('\\', ''), width, height, quality_score))

        # 按质量分数排序
        valid_images.sort(key=lambda x: x[3], reverse=True)

        if valid_images:
            # 从前5张高质量图片中随机选择一张
            top_images = valid_images[:5] if len(valid_images) >= 5 else valid_images
            selected = random.choice(top_images)
            logger.info(f"Selected Sogou image: {selected[1]}x{selected[2]}, score: {selected[3]:.2f}")
            return selected[0]

        return None
    except Exception as e:
        logger.error(f"Error fetching image from Sogou for {query}: {e}")
        return None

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
        'Referer': 'https://image.baidu.com/',
        'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive'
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
            from PIL import ImageEnhance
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
        from PIL import ImageDraw, ImageFont, ImageFilter, ImageEnhance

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
        specific_terms = [
            "大学校园", "校园风光", "校园景观", "大学建筑",
            "校园全景", "大学标志性建筑", "大学主楼"
        ]
        # 随机选择一个特定术语，避免所有图片都使用相同的查询
        specific_term = random.choice(specific_terms)
        query = f"{base_query} {keyword} {specific_term} 高清实景"
    else:  # 景点类
        # 景点类查询优化
        specific_terms = [
            "旅游景点", "风景名胜", "景区全景", "著名景点",
            "旅游胜地", "景区实拍", "风景区", "标志性景观"
        ]
        specific_term = random.choice(specific_terms)
        query = f"{base_query} {keyword} {specific_term} 高清实景"

    return query

# 主函数
def crawl_location_images():
    """爬取所有地点的图片并保存为统一尺寸"""
    # 目标图片尺寸
    TARGET_SIZE = (1200, 800)

    locations = extract_locations_from_sql(SQL_FILE_PATH)
    logger.info(f"Found {len(locations)} locations in SQL file")

    success_count = 0
    baidu_count = 0
    bing_count = 0
    sogou_count = 0
    fallback_count = 0

    # 创建进度计数器
    total_locations = len(locations)

    for index, location in enumerate(locations):
        location_id = location['id']
        name = location['name']
        location_type = location['type']
        keyword = location['keyword']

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

        # 尝试多个搜索引擎，按优先级排序

        # 1. 首先尝试百度图片 (通常有最多的中文内容)
        logger.info(f"Trying Baidu Images for {name}...")
        image_url = get_baidu_image_url(search_query)

        if image_url and download_and_save_image(image_url, file_path, TARGET_SIZE):
            logger.info(f"Successfully saved Baidu image for {name}")
            success_count += 1
            baidu_count += 1
            # 随机延迟，避免被封IP
            time.sleep(random.uniform(1.5, 3.5))
            continue

        # 2. 如果百度失败，尝试必应图片
        logger.info(f"Baidu failed. Trying Bing Images for {name}...")
        image_url = get_bing_image_url(search_query)

        if image_url and download_and_save_image(image_url, file_path, TARGET_SIZE):
            logger.info(f"Successfully saved Bing image for {name}")
            success_count += 1
            bing_count += 1
            time.sleep(random.uniform(1.5, 3.5))
            continue

        # 3. 如果必应失败，尝试搜狗图片
        logger.info(f"Bing failed. Trying Sogou Images for {name}...")
        image_url = get_sogou_image_url(search_query)

        if image_url and download_and_save_image(image_url, file_path, TARGET_SIZE):
            logger.info(f"Successfully saved Sogou image for {name}")
            success_count += 1
            sogou_count += 1
            time.sleep(random.uniform(1.5, 3.5))
            continue

        # 4. 如果所有搜索引擎都失败，尝试放宽搜索条件
        logger.info(f"All search engines failed with specific query. Trying with simpler query...")
        simple_query = name  # 只使用地点名称

        # 尝试百度简单查询
        image_url = get_baidu_image_url(simple_query)
        if image_url and download_and_save_image(image_url, file_path, TARGET_SIZE):
            logger.info(f"Successfully saved Baidu image with simple query for {name}")
            success_count += 1
            baidu_count += 1
            time.sleep(random.uniform(1.5, 3.5))
            continue

        # 5. 如果所有尝试都失败，创建备用图片
        logger.info(f"All search attempts failed. Creating fallback image for {name}...")
        if create_fallback_image(location, file_path, TARGET_SIZE):
            success_count += 1
            fallback_count += 1
            logger.info(f"Created fallback image for {name}")
        else:
            logger.error(f"Failed to create any image for {name}")

        # 随机延迟，避免被封IP
        time.sleep(random.uniform(1.5, 3.5))

    # 打印最终统计信息
    logger.info(f"Completed: {success_count}/{len(locations)} images updated")
    logger.info(f"Baidu: {baidu_count}, Bing: {bing_count}, Sogou: {sogou_count}, Fallback: {fallback_count}")

    # 如果有失败的图片，提供建议
    if success_count < len(locations):
        logger.warning(f"Failed to process {len(locations) - success_count} images.")
        logger.warning("You may want to run the script again to retry the failed images.")
    else:
        logger.info("All images were successfully processed!")

if __name__ == "__main__":
    crawl_location_images()
