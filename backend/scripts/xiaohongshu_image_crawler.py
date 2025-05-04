"""
小红书景点图片爬虫 - 从小红书获取高质量景点和大学图片

特点：
1. 专门从小红书获取高质量景点和大学图片
2. 模拟真实用户行为，避免被反爬
3. 确保所有图片具有相同的尺寸和质量
4. 针对大学和景点分别优化搜索关键词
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
from PIL import Image, ImageEnhance
from io import BytesIO
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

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
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.81 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Safari/605.1.15',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
    ]
    return random.choice(user_agents)

# 初始化Selenium WebDriver
def init_webdriver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # 无头模式
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument(f"user-agent={get_random_user_agent()}")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # 避免被检测为自动化工具
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(ChromeDriverManager().install(), options=chrome_options)

    # 修改navigator.webdriver属性，避免被检测
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    return driver

# 从小红书获取景点图片URL
def get_xiaohongshu_image_urls(query, driver):
    """从小红书获取景点图片URL"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.xiaohongshu.com/search_result?keyword={encoded_query}&source=web_search"

    image_urls = []

    try:
        # 访问搜索页面
        driver.get(url)

        # 等待页面加载
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-result-container"))
        )

        # 随机等待，模拟人类行为
        time.sleep(random.uniform(2, 4))

        # 滚动页面以加载更多内容
        for _ in range(3):
            driver.execute_script("window.scrollBy(0, 800)")
            time.sleep(random.uniform(1, 2))

        # 查找笔记卡片
        note_cards = driver.find_elements(By.CSS_SELECTOR, ".note-item")

        # 如果找不到笔记卡片，可能是选择器变了，尝试其他选择器
        if not note_cards:
            note_cards = driver.find_elements(By.CSS_SELECTOR, ".cover-item")

        # 如果还是找不到，尝试更通用的选择器
        if not note_cards:
            note_cards = driver.find_elements(By.CSS_SELECTOR, "[data-v-note-item]")

        logger.info(f"Found {len(note_cards)} note cards for {query}")

        # 从笔记卡片中提取图片URL
        for card in note_cards[:10]:  # 只处理前10个笔记
            try:
                # 尝试不同的选择器找到图片元素
                img_element = card.find_element(By.CSS_SELECTOR, "img")
                img_url = img_element.get_attribute("src")

                if img_url and not img_url.endswith('.gif'):
                    # 处理图片URL，获取高质量版本
                    if "?imageView2" in img_url:
                        img_url = img_url.split("?imageView2")[0]

                    # 确保URL是完整的
                    if img_url.startswith("//"):
                        img_url = "https:" + img_url

                    image_urls.append(img_url)
            except NoSuchElementException:
                continue

        # 如果没有找到图片，尝试从页面源码中提取
        if not image_urls:
            page_source = driver.page_source

            # 尝试提取JSON数据
            json_pattern = r'"imageList":\s*\[(.*?)\]'
            json_matches = re.search(json_pattern, page_source)

            if json_matches:
                image_data = f"[{json_matches.group(1)}]"
                try:
                    image_list = json.loads(image_data)
                    for img in image_list:
                        if isinstance(img, dict) and 'url' in img:
                            image_urls.append(img['url'])
                        elif isinstance(img, str):
                            image_urls.append(img)
                except:
                    pass

            # 如果没有找到JSON数据，尝试直接提取图片URL
            if not image_urls:
                img_pattern = r'(https?://ci\.xiaohongshu\.com/[^"\']+)'
                img_matches = re.findall(img_pattern, page_source)
                image_urls.extend(img_matches)

        return image_urls
    except Exception as e:
        logger.error(f"Error fetching images from Xiaohongshu for {query}: {e}")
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
        'Referer': 'https://www.xiaohongshu.com/'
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
        specific_terms = [
            "校园风光", "校园美景", "大学风景", "大学建筑",
            "校园全景", "大学标志性建筑", "大学主楼"
        ]
        # 随机选择一个特定术语，避免所有图片都使用相同的查询
        specific_term = random.choice(specific_terms)
        query = f"{base_query} {specific_term}"
    else:  # 景点类
        # 景点类查询优化
        specific_terms = [
            "旅游", "风景", "景点", "美景",
            "旅行", "打卡", "风景区", "景区"
        ]
        specific_term = random.choice(specific_terms)
        query = f"{base_query} {specific_term}"

    return query

# 主函数
def crawl_xiaohongshu_images():
    """从小红书爬取所有地点的图片并保存为统一尺寸"""
    # 目标图片尺寸
    TARGET_SIZE = (1200, 800)

    locations = extract_locations_from_sql(SQL_FILE_PATH)
    logger.info(f"Found {len(locations)} locations in SQL file")

    success_count = 0
    xiaohongshu_count = 0
    fallback_count = 0

    # 初始化WebDriver
    driver = init_webdriver()
    logger.info("WebDriver initialized")

    try:
        # 先访问小红书首页，设置cookies
        driver.get("https://www.xiaohongshu.com")
        time.sleep(5)  # 等待页面加载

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

            # 从小红书获取图片URL
            image_urls = get_xiaohongshu_image_urls(search_query, driver)

            image_saved = False

            if image_urls:
                logger.info(f"Found {len(image_urls)} images from Xiaohongshu for {name}")

                # 随机选择一张图片
                random.shuffle(image_urls)  # 随机打乱顺序

                # 尝试下载图片，直到成功或尝试完所有URL
                for url in image_urls[:5]:  # 最多尝试前5张图片
                    if download_and_save_image(url, file_path, TARGET_SIZE):
                        logger.info(f"Successfully saved Xiaohongshu image for {name}")
                        success_count += 1
                        xiaohongshu_count += 1
                        image_saved = True
                        break

            # 如果小红书没有找到图片，创建备用图片
            if not image_saved:
                logger.info(f"Xiaohongshu search failed. Creating fallback image for {name}...")
                if create_fallback_image(location, file_path, TARGET_SIZE):
                    success_count += 1
                    fallback_count += 1
                    logger.info(f"Created fallback image for {name}")
                else:
                    logger.error(f"Failed to create any image for {name}")

            # 随机延迟，避免被封IP
            time.sleep(random.uniform(3, 5))

        # 打印最终统计信息
        logger.info(f"Completed: {success_count}/{len(locations)} images updated")
        logger.info(f"Xiaohongshu: {xiaohongshu_count}, Fallback: {fallback_count}")

        # 如果有失败的图片，提供建议
        if success_count < len(locations):
            logger.warning(f"Failed to process {len(locations) - success_count} images.")
            logger.warning("You may want to run the script again to retry the failed images.")
        else:
            logger.info("All images were successfully processed!")

    finally:
        # 关闭WebDriver
        driver.quit()
        logger.info("WebDriver closed")

if __name__ == "__main__":
    crawl_xiaohongshu_images()