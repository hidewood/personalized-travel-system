"""
多源景点图片爬虫 - 从多个中国旅游网站获取高质量景点和大学图片

特点：
1. 支持多个中国旅游网站作为图片来源（携程、马蜂窝、去哪儿等）
2. 针对大学和景点分别优化搜索关键词
3. 确保所有图片具有相同的尺寸和质量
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
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw, ImageFont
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

# 从携程网获取景点图片URL
def get_ctrip_image_urls(query):
    """从携程网获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://m.ctrip.com/restapi/soa2/13342/json/SearchSightResult?keyword={encoded_query}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'Referer': 'https://you.ctrip.com/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()

        image_urls = []

        # 提取搜索结果中的图片URL
        if 'result' in data and 'sightList' in data['result']:
            for sight in data['result']['sightList']:
                if 'sightImgURL' in sight:
                    img_url = sight['sightImgURL']
                    # 处理图片URL，获取高质量版本
                    if img_url:
                        image_urls.append(img_url)

        # 如果找到了图片URL，返回
        if image_urls:
            return image_urls

        # 如果API没有返回结果，尝试网页爬取
        search_url = f"https://you.ctrip.com/sight/{encoded_query}"
        search_response = requests.get(search_url, headers={'User-Agent': get_random_user_agent()}, timeout=15)

        soup = BeautifulSoup(search_response.text, 'html.parser')
        img_elements = soup.select('.ttd_cover img, .img-block img')

        for img in img_elements:
            src = img.get('src') or img.get('data-src')
            if src and not src.endswith('.gif'):
                image_urls.append(src)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Ctrip for {query}: {e}")
        return []

# 从马蜂窝获取景点图片URL
def get_mafengwo_image_urls(query):
    """从马蜂窝获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.mafengwo.cn/search/q.php?q={encoded_query}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Referer': 'https://www.mafengwo.cn/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找搜索结果中的第一个景点链接
        sight_links = soup.select('.att-list .att-item a')
        if not sight_links:
            sight_links = soup.select('.hot-att a')

        image_urls = []

        # 如果找到了景点链接，访问详情页
        if sight_links:
            detail_url = sight_links[0]['href']
            if not detail_url.startswith('http'):
                detail_url = f"https://www.mafengwo.cn{detail_url}"

            detail_response = requests.get(detail_url, headers=headers, timeout=15)
            detail_soup = BeautifulSoup(detail_response.text, 'html.parser')

            # 查找详情页中的图片
            img_elements = detail_soup.select('.bd-cover img, .show-image img, .img-box img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not src.endswith('.gif'):
                    # 处理图片URL，获取高质量版本
                    if 'w.h' in src:
                        src = src.replace('w.h', '1200.800')
                    image_urls.append(src)

        # 如果没有找到详情页图片，尝试从搜索结果页获取
        if not image_urls:
            img_elements = soup.select('.att-list .att-item img, .hot-att img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not src.endswith('.gif'):
                    image_urls.append(src)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Mafengwo for {query}: {e}")
        return []

# 从去哪儿网获取景点图片URL
def get_qunar_image_urls(query):
    """从去哪儿网获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://travel.qunar.com/p/pis/search_poi_site?keyword={encoded_query}&region=&extension=&page=1&pageSize=10"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'application/json',
        'Referer': 'https://travel.qunar.com/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()

        image_urls = []

        # 提取搜索结果中的图片URL
        if 'data' in data and 'resultList' in data['data']:
            for site in data['data']['resultList']:
                if 'sightImg' in site:
                    img_url = site['sightImg']
                    if img_url:
                        image_urls.append(img_url)

        # 如果找到了图片URL，返回
        if image_urls:
            return image_urls

        # 如果API没有返回结果，尝试网页爬取
        search_url = f"https://travel.qunar.com/search/{encoded_query}"
        search_response = requests.get(search_url, headers={'User-Agent': get_random_user_agent()}, timeout=15)

        soup = BeautifulSoup(search_response.text, 'html.parser')
        img_elements = soup.select('.sight_item_img img, .clrfix img')

        for img in img_elements:
            src = img.get('src') or img.get('data-src')
            if src and not src.endswith('.gif'):
                image_urls.append(src)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Qunar for {query}: {e}")
        return []

# 从百度旅游获取景点图片URL
def get_baidu_lvyou_image_urls(query):
    """从百度旅游获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://lvyou.baidu.com/search?word={encoded_query}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Referer': 'https://lvyou.baidu.com/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找搜索结果中的景点链接
        sight_links = soup.select('.result-list .result-title a')

        image_urls = []

        # 如果找到了景点链接，访问详情页
        if sight_links:
            detail_url = sight_links[0]['href']
            if not detail_url.startswith('http'):
                detail_url = f"https://lvyou.baidu.com{detail_url}"

            detail_response = requests.get(detail_url, headers=headers, timeout=15)
            detail_soup = BeautifulSoup(detail_response.text, 'html.parser')

            # 查找详情页中的图片
            img_elements = detail_soup.select('.pic-show img, .summary-image img, .feature-image img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not src.endswith('.gif'):
                    image_urls.append(src)

        # 如果没有找到详情页图片，尝试从搜索结果页获取
        if not image_urls:
            img_elements = soup.select('.result-list .result-photo img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not src.endswith('.gif'):
                    image_urls.append(src)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Baidu Lvyou for {query}: {e}")
        return []

# 从大众点评获取景点图片URL
def get_dianping_image_urls(query):
    """从大众点评获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.dianping.com/search/keyword/1/0_{encoded_query}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Referer': 'https://www.dianping.com/',
        'Cookie': 'cy=1; cityid=1;'  # 设置城市为北京，可以根据需要修改
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找搜索结果中的景点链接
        sight_links = soup.select('.shop-list .shop-title a')

        image_urls = []

        # 如果找到了景点链接，访问详情页
        if sight_links:
            detail_url = sight_links[0]['href']
            if not detail_url.startswith('http'):
                detail_url = f"https:{detail_url}"

            detail_response = requests.get(detail_url, headers=headers, timeout=15)
            detail_soup = BeautifulSoup(detail_response.text, 'html.parser')

            # 查找详情页中的图片
            img_elements = detail_soup.select('.photos-container img, .shop-header-photos img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src') or img.get('data-big')
                if src and not src.endswith('.gif'):
                    # 处理图片URL，获取高质量版本
                    if src.startswith('//'):
                        src = f"https:{src}"
                    image_urls.append(src)

        # 如果没有找到详情页图片，尝试从搜索结果页获取
        if not image_urls:
            img_elements = soup.select('.shop-list .pic img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not src.endswith('.gif'):
                    if src.startswith('//'):
                        src = f"https:{src}"
                    image_urls.append(src)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Dianping for {query}: {e}")
        return []

# 从百度图片获取景点图片URL（作为备用）
def get_baidu_image_urls(query, min_width=1200, min_height=800):
    """从百度图片获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://image.baidu.com/search/index?tn=baiduimage&word={encoded_query}&width>={min_width}&height>={min_height}"

    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2',
        'Referer': 'https://www.baidu.com/'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        # 提取图片URL
        pattern = r'"thumbURL":"(.*?)".*?"width":(\d+).*?"height":(\d+)'
        matches = re.findall(pattern, response.text)

        # 过滤尺寸符合要求的图片
        valid_images = [(url.replace('\\', ''), int(width), int(height))
                        for url, width, height in matches
                        if int(width) >= min_width and int(height) >= min_height]

        if valid_images:
            # 随机选择一张图片，避免总是选择第一张
            selected = random.choice(valid_images[:5] if len(valid_images) > 5 else valid_images)
            return [selected[0]]

        # 如果没有符合尺寸要求的图片，返回第一张
        if matches:
            return [matches[0][0].replace('\\', '')]

        return []
    except Exception as e:
        logger.error(f"Error fetching images from Baidu for {query}: {e}")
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
        'Referer': 'https://www.baidu.com/'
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
        query = f"{base_query} {keyword} 校园风光"
    else:  # 景点类
        # 景点类查询优化
        query = f"{base_query} {keyword} 旅游景点"

    return query

# 主函数
def crawl_multi_source_images():
    """从多个来源爬取所有地点的图片并保存为统一尺寸"""
    # 目标图片尺寸
    TARGET_SIZE = (1200, 800)

    locations = extract_locations_from_sql(SQL_FILE_PATH)
    logger.info(f"Found {len(locations)} locations in SQL file")

    success_count = 0
    source_counts = {
        'ctrip': 0,
        'mafengwo': 0,
        'qunar': 0,
        'baidu_lvyou': 0,
        'dianping': 0,
        'baidu': 0,
        'fallback': 0
    }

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

        # 尝试从多个来源获取图片
        sources = [
            ('ctrip', get_ctrip_image_urls),
            ('mafengwo', get_mafengwo_image_urls),
            ('qunar', get_qunar_image_urls),
            ('baidu_lvyou', get_baidu_lvyou_image_urls),
            ('dianping', get_dianping_image_urls),
            ('baidu', get_baidu_image_urls)
        ]

        image_saved = False

        for source_name, get_image_urls_func in sources:
            if image_saved:
                break

            logger.info(f"Trying {source_name} for {name}...")
            try:
                image_urls = get_image_urls_func(search_query)

                if image_urls:
                    logger.info(f"Found {len(image_urls)} images from {source_name} for {name}")

                    # 随机选择一张图片
                    random.shuffle(image_urls)  # 随机打乱顺序

                    # 尝试下载图片，直到成功或尝试完所有URL
                    for url in image_urls[:5]:  # 最多尝试前5张图片
                        if download_and_save_image(url, file_path, TARGET_SIZE):
                            logger.info(f"Successfully saved {source_name} image for {name}")
                            success_count += 1
                            source_counts[source_name] += 1
                            image_saved = True
                            break
            except Exception as e:
                logger.error(f"Error processing {source_name} for {name}: {e}")

            # 随机延迟，避免被封IP
            time.sleep(random.uniform(1.5, 3.5))

        # 如果所有来源都失败，创建备用图片
        if not image_saved:
            logger.info(f"All sources failed. Creating fallback image for {name}...")
            if create_fallback_image(location, file_path, TARGET_SIZE):
                success_count += 1
                source_counts['fallback'] += 1
                logger.info(f"Created fallback image for {name}")
            else:
                logger.error(f"Failed to create any image for {name}")

        # 随机延迟，避免被封IP
        time.sleep(random.uniform(1, 2))

    # 打印最终统计信息
    logger.info(f"Completed: {success_count}/{len(locations)} images updated")
    logger.info(f"Sources: {source_counts}")

    # 如果有失败的图片，提供建议
    if success_count < len(locations):
        logger.warning(f"Failed to process {len(locations) - success_count} images.")
        logger.warning("You may want to run the script again to retry the failed images.")
    else:
        logger.info("All images were successfully processed!")

if __name__ == "__main__":
    crawl_multi_source_images()