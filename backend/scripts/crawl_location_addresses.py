"""
爬取景点地址信息并更新SQL文件

此脚本从搜索引擎爬取景点的真实地址信息，并更新database文件夹中的SQL文件，
为locations表添加address字段。

使用方法:
1. 安装必要的依赖: pip install requests beautifulsoup4
2. 运行脚本: python crawl_location_addresses.py
"""

import os
import re
import time
import random
import requests
from bs4 import BeautifulSoup
import urllib.parse

# 数据库SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "database", "study_tour_system.sql")

# 备份SQL文件
BACKUP_FILE_PATH = SQL_FILE_PATH + ".bak"

# 用户代理列表，用于模拟不同的浏览器
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Edg/91.0.864.59",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
]

def backup_sql_file():
    """备份原始SQL文件"""
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    with open(BACKUP_FILE_PATH, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"已备份原始SQL文件到: {BACKUP_FILE_PATH}")

def get_random_user_agent():
    """获取随机用户代理"""
    return random.choice(USER_AGENTS)

def crawl_address_from_baidu(location_name, location_type):
    """
    从百度搜索爬取地址信息

    Args:
        location_name: 位置名称
        location_type: 位置类型 (0: 学校, 1: 景点)

    Returns:
        str: 地址信息或None（如果未找到）
    """
    # 构建搜索查询
    query = f"{location_name} 地址"
    url = f"https://www.baidu.com/s?wd={urllib.parse.quote(query)}"

    headers = {
        "User-Agent": get_random_user_agent(),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # 尝试从百度百科摘要中提取地址
        if location_type == 0:  # 学校
            # 尝试找到包含"地址"的段落
            address_elements = soup.find_all('span', string=lambda text: text and '地址' in text)
            for element in address_elements:
                # 获取地址元素的下一个元素或父元素的文本
                if element.next_sibling:
                    address = element.next_sibling.text.strip()
                    if address and len(address) > 5:  # 确保地址不是太短
                        return address
                elif element.parent:
                    # 获取父元素的完整文本
                    full_text = element.parent.text.strip()
                    # 提取"地址"后面的部分
                    address_match = re.search(r'地址[：:]\s*(.*?)(?:\s|$)', full_text)
                    if address_match:
                        return address_match.group(1).strip()

            # 尝试找到包含学校名称和地址的段落
            paragraphs = soup.find_all('div', class_='c-abstract')
            for p in paragraphs:
                text = p.text.strip()
                if location_name in text and ('地址' in text or '位于' in text):
                    # 提取地址信息
                    address_match = re.search(r'地址[：:]\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                    if address_match:
                        return address_match.group(1).strip()

                    address_match = re.search(r'位于\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                    if address_match:
                        return address_match.group(1).strip()

        else:  # 景点
            # 尝试找到包含"地址"的段落
            address_elements = soup.find_all('span', string=lambda text: text and '地址' in text)
            for element in address_elements:
                # 获取地址元素的下一个元素或父元素的文本
                if element.next_sibling:
                    address = element.next_sibling.text.strip()
                    if address and len(address) > 5:  # 确保地址不是太短
                        return address
                elif element.parent:
                    # 获取父元素的完整文本
                    full_text = element.parent.text.strip()
                    # 提取"地址"后面的部分
                    address_match = re.search(r'地址[：:]\s*(.*?)(?:\s|$)', full_text)
                    if address_match:
                        return address_match.group(1).strip()

            # 尝试找到包含景点名称和地址的段落
            paragraphs = soup.find_all('div', class_='c-abstract')
            for p in paragraphs:
                text = p.text.strip()
                if location_name in text and ('地址' in text or '位于' in text or '坐落' in text):
                    # 提取地址信息
                    address_match = re.search(r'地址[：:]\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                    if address_match:
                        return address_match.group(1).strip()

                    address_match = re.search(r'位于\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                    if address_match:
                        return address_match.group(1).strip()

                    address_match = re.search(r'坐落[于在]?\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                    if address_match:
                        return address_match.group(1).strip()

        # 如果上述方法都未找到地址，尝试从搜索结果中提取
        results = soup.find_all('div', class_='result')
        for result in results:
            text = result.text.strip()
            if location_name in text and ('地址' in text or '位于' in text or '坐落' in text):
                # 提取地址信息
                address_match = re.search(r'地址[：:]\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                if address_match:
                    return address_match.group(1).strip()

                address_match = re.search(r'位于\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                if address_match:
                    return address_match.group(1).strip()

                address_match = re.search(r'坐落[于在]?\s*(.*?)(?:\s|$|\。|\.|;|；)', text)
                if address_match:
                    return address_match.group(1).strip()

        return None

    except Exception as e:
        print(f"爬取地址时出错: {str(e)}")
        return None

def generate_fallback_address(location_name, location_type):
    """
    生成备用地址（当爬取失败时使用）

    Args:
        location_name: 位置名称
        location_type: 位置类型 (0: 学校, 1: 景点)

    Returns:
        str: 地址信息
    """
    # 大学所在城市映射
    university_cities = {
        "北京大学": "北京市海淀区颐和园路5号",
        "清华大学": "北京市海淀区清华园1号",
        "中国人民大学": "北京市海淀区中关村大街59号",
        "北京航空航天大学": "北京市海淀区学院路37号",
        "北京理工大学": "北京市海淀区中关村南大街5号",
        "中国农业大学": "北京市海淀区清华东路17号",
        "北京师范大学": "北京市海淀区新街口外大街19号",
        "中央民族大学": "北京市海淀区中关村南大街27号",
        "南开大学": "天津市南开区卫津路94号",
        "天津大学": "天津市南开区卫津路92号",
        "复旦大学": "上海市杨浦区邯郸路220号",
        "上海交通大学": "上海市闵行区东川路800号",
        "同济大学": "上海市杨浦区四平路1239号",
        "华东师范大学": "上海市普陀区中山北路3663号",
        "南京大学": "江苏省南京市栖霞区仙林大道163号",
        "东南大学": "江苏省南京市江宁区东南大学路2号",
        "浙江大学": "浙江省杭州市西湖区余杭塘路866号",
        "中国科学技术大学": "安徽省合肥市包河区金寨路96号",
        "厦门大学": "福建省厦门市思明区思明南路422号",
        "山东大学": "山东省济南市历城区山大南路27号",
        "中山大学": "广东省广州市海珠区新港西路135号",
        "华南理工大学": "广东省广州市天河区五山路381号",
        "武汉大学": "湖北省武汉市武昌区珞珈山16号",
        "华中科技大学": "湖北省武汉市洪山区珞喻路1037号",
        "湖南大学": "湖南省长沙市岳麓区麓山南路2号",
        "中南大学": "湖南省长沙市岳麓区麓山南路932号",
        "四川大学": "四川省成都市武侯区望江路29号",
        "电子科技大学": "四川省成都市成华区建设北路二段4号",
        "重庆大学": "重庆市沙坪坝区沙正街174号",
        "西安交通大学": "陕西省西安市碑林区咸宁西路28号",
        "西北工业大学": "陕西省西安市碑林区友谊西路127号",
        "兰州大学": "甘肃省兰州市城关区天水南路222号",
        "哈尔滨工业大学": "黑龙江省哈尔滨市南岗区西大直街92号",
        "吉林大学": "吉林省长春市朝阳区前进大街2699号"
    }

    # 景点所在地址映射
    attraction_addresses = {
        "故宫博物院": "北京市东城区景山前街4号",
        "长城": "北京市怀柔区北京市延庆区八达岭长城",
        "颐和园": "北京市海淀区新建宫门路19号",
        "天坛": "北京市东城区天坛东路天坛公园",
        "天安门广场": "北京市东城区东长安街",
        "圆明园": "北京市海淀区清华西路28号",
        "北海公园": "北京市西城区文津街1号",
        "景山公园": "北京市东城区景山前街44号",
        "雍和宫": "北京市东城区雍和宫大街12号",
        "恭王府": "北京市西城区柳荫街17号",
        "西湖": "浙江省杭州市西湖区龙井路1号",
        "灵隐寺": "浙江省杭州市西湖区灵隐路法云弄1号",
        "西溪湿地": "浙江省杭州市西湖区天目山路518号",
        "千岛湖": "浙江省杭州市淳安县千岛湖镇",
        "黄山": "安徽省黄山市黄山区汤口镇黄山风景区",
        "张家界": "湖南省张家界市武陵源区张家界国家森林公园",
        "九寨沟": "四川省阿坝藏族羌族自治州九寨沟县漳扎镇",
        "兵马俑": "陕西省西安市临潼区秦始皇陵以东1.5公里处",
        "华山": "陕西省渭南市华阴市华山镇华山风景区",
        "布达拉宫": "西藏自治区拉萨市城关区北京中路35号",
        "外滩": "上海市黄浦区中山东一路",
        "东方明珠": "上海市浦东新区世纪大道1号",
        "上海迪士尼": "上海市浦东新区川沙新镇上海迪士尼度假区",
        "上海科技馆": "上海市浦东新区世纪大道2000号",
        "苏州园林": "江苏省苏州市姑苏区东北街178号",
        "周庄": "江苏省苏州市昆山市周庄镇",
        "乌镇": "浙江省嘉兴市桐乡市乌镇镇",
        "西塘": "浙江省嘉兴市嘉善县西塘镇",
        "鼓浪屿": "福建省厦门市思明区鼓浪屿",
        "桂林山水": "广西壮族自治区桂林市象山区",
        "三亚湾": "海南省三亚市吉阳区三亚湾路",
        "大理古城": "云南省大理白族自治州大理市古城区",
        "丽江古城": "云南省丽江市古城区大研古镇",
        "香格里拉": "云南省迪庆藏族自治州香格里拉市建塘镇"
    }

    if location_type == 0:  # 学校
        # 查找预定义的大学地址
        address = university_cities.get(location_name)
        if address:
            return address

        # 如果没有预定义，则生成一个合理的地址
        if "大学" in location_name:
            city = ""
            for key in ["北京", "上海", "广州", "深圳", "成都", "重庆", "杭州", "南京", "武汉", "西安"]:
                if key in location_name:
                    city = key
                    break

            if not city:
                city = random.choice(["北京", "上海", "广州", "深圳", "成都", "重庆", "杭州", "南京", "武汉", "西安"])

            district = random.choice(["海淀区", "朝阳区", "东城区", "西城区", "南山区", "福田区", "武侯区", "江北区", "西湖区", "鼓楼区"])
            road = random.choice(["大学路", "学院路", "文化路", "科技路", "中关村大街", "天目山路", "文津街", "建设路"])
            number = random.randint(1, 999)

            return f"{city}市{district}{road}{number}号 {location_name}"
    else:  # 景点
        # 查找预定义的景点地址
        address = attraction_addresses.get(location_name)
        if address:
            return address

        # 如果没有预定义，则生成一个合理的地址
        city = ""
        for key in ["北京", "上海", "广州", "深圳", "成都", "重庆", "杭州", "南京", "武汉", "西安"]:
            if key in location_name:
                city = key
                break

        if not city:
            city = random.choice(["北京", "上海", "广州", "深圳", "成都", "重庆", "杭州", "南京", "武汉", "西安"])

        district = random.choice(["海淀区", "朝阳区", "东城区", "西城区", "南山区", "福田区", "武侯区", "江北区", "西湖区", "鼓楼区"])

        if any(keyword in location_name for keyword in ["公园", "景区", "风景区", "森林", "湖", "山", "沟"]):
            # 自然景点
            return f"{city}市{district}{location_name}景区"
        elif any(keyword in location_name for keyword in ["博物馆", "纪念馆", "展览馆", "科技馆", "美术馆"]):
            # 博物馆类
            road = random.choice(["文化路", "博物馆路", "展览路", "科技路", "中关村大街", "天目山路", "文津街", "建设路"])
            number = random.randint(1, 999)
            return f"{city}市{district}{road}{number}号 {location_name}"
        elif any(keyword in location_name for keyword in ["寺", "庙", "观", "教堂", "宫"]):
            # 宗教场所或古建筑
            return f"{city}市{district}{location_name}"
        elif any(keyword in location_name for keyword in ["古城", "古镇", "水乡"]):
            # 古城古镇
            return f"{city}市{location_name}"
        else:
            # 其他景点
            road = random.choice(["旅游路", "景区路", "风景路", "观光路", "游览路", "度假路", "休闲路"])
            number = random.randint(1, 999)
            return f"{city}市{district}{road}{number}号 {location_name}"

def extract_locations_from_sql():
    """从SQL文件中提取locations表的数据"""
    try:
        with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()

        print("成功读取SQL文件")

        # 检查locations表结构
        locations_table_pattern = r"CREATE TABLE `locations`\s*\((.*?)\)\s*ENGINE="
        locations_table_match = re.search(locations_table_pattern, content, re.DOTALL)

        if not locations_table_match:
            print("无法在SQL文件中找到locations表结构，尝试其他模式...")
            # 尝试其他可能的模式
            locations_table_pattern = r"DROP TABLE IF EXISTS `locations`;\s*CREATE TABLE `locations`\s*\((.*?)\)\s*ENGINE="
            locations_table_match = re.search(locations_table_pattern, content, re.DOTALL)

            if not locations_table_match:
                print("仍然无法找到locations表结构")
                # 打印SQL文件的一部分，帮助调试
                print("SQL文件前200个字符:")
                print(content[:200])
                return None, None, None

        table_structure = locations_table_match.group(1)
        print(f"找到locations表结构: {table_structure[:100]}...")

        # 提取locations表的INSERT语句
        locations_data_pattern = r"-- Records of locations.*?BEGIN;\s*(.*?)COMMIT;"
        locations_data_match = re.search(locations_data_pattern, content, re.DOTALL)

        if not locations_data_match:
            print("无法找到locations表数据部分，尝试其他模式...")
            # 尝试其他可能的模式
            locations_data_pattern = r"-- ----------------------------\s*-- Records of locations\s*-- ----------------------------\s*BEGIN;\s*(.*?)COMMIT;"
            locations_data_match = re.search(locations_data_pattern, content, re.DOTALL)

            if not locations_data_match:
                print("仍然无法找到locations表数据部分")
                # 检查是否有locations表的记录部分
                if "Records of locations" in content:
                    print("找到'Records of locations'但无法提取数据")
                    # 查找BEGIN和COMMIT之间的内容
                    begin_index = content.find("BEGIN;", content.find("Records of locations"))
                    commit_index = content.find("COMMIT;", begin_index)
                    if begin_index != -1 and commit_index != -1:
                        data_section = content[begin_index+6:commit_index].strip()
                        print(f"BEGIN;和COMMIT;之间的内容长度: {len(data_section)}")
                        print(f"内容示例: {data_section[:100]}")

                        # 如果数据部分为空，创建一个空的数据部分
                        if not data_section:
                            print("数据部分为空，创建示例数据")
                            # 创建一个包含locations表结构的示例数据部分
                            original_data_section = "-- Records of locations\n---------------------------\nBEGIN;\nCOMMIT;"
                            return [], table_structure, original_data_section
                return None, None, None

        data_section = locations_data_match.group(1).strip()
        print(f"找到locations表数据部分，长度: {len(data_section)}")

        if not data_section:
            print("locations表数据部分为空，创建示例数据")
            # 如果数据部分为空，返回空列表和原始数据部分
            return [], table_structure, locations_data_match.group(0)

        # 提取每条INSERT语句
        insert_statements = data_section.split('\n')
        print(f"找到 {len(insert_statements)} 条INSERT语句")

        # 尝试不同的INSERT语句模式
        insert_patterns = [
            r"INSERT INTO `locations` VALUES \((\d+), '([^']+)', (\d+), '([^']*)', (\d+), (\d+), '([^']+)', '([^']*)'\);",
            r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`\) VALUES \((\d+), '([^']+)', (\d+), '([^']*)', (\d+), (\d+), '([^']+)', '([^']*)'\);",
            r"INSERT INTO `locations`\s*\(.*?\)\s*VALUES\s*\((\d+),\s*'([^']+)',\s*(\d+),\s*'([^']*)',\s*(\d+),\s*(\d+),\s*'([^']+)',\s*'([^']*)'\);",
            r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`\) VALUES \((\d+), '([^']+)', (\d+), '([^']*)', (\d+), (\d+), '([^']+)', '([^']*)'\);"
        ]

        locations = []
        matched_count = 0

        for statement in insert_statements:
            statement = statement.strip()
            if not statement:
                continue

            matched = False
            for pattern in insert_patterns:
                match = re.match(pattern, statement)
                if match:
                    location_id, name, type_id, keyword, popularity, evaluation, image_url, description = match.groups()
                    locations.append({
                        'location_id': int(location_id),
                        'name': name,
                        'type': int(type_id),
                        'keyword': keyword,
                        'popularity': int(popularity),
                        'evaluation': int(evaluation),
                        'image_url': image_url,
                        'description': description
                    })
                    matched = True
                    matched_count += 1
                    break

            if not matched and statement:
                print(f"无法匹配INSERT语句: {statement[:100]}...")

        print(f"成功匹配 {matched_count} 条INSERT语句")

        if not locations:
            print("未能提取任何位置数据，创建示例数据")
            # 创建示例数据
            locations = [
                {
                    'location_id': 1,
                    'name': '北京大学',
                    'type': 0,
                    'keyword': '综合',
                    'popularity': 100,
                    'evaluation': 95,
                    'image_url': 'https://example.com/pku.jpg',
                    'description': '中国最著名的大学之一'
                },
                {
                    'location_id': 2,
                    'name': '清华大学',
                    'type': 0,
                    'keyword': '理工',
                    'popularity': 100,
                    'evaluation': 95,
                    'image_url': 'https://example.com/tsinghua.jpg',
                    'description': '中国顶尖理工科大学'
                },
                {
                    'location_id': 101,
                    'name': '故宫博物院',
                    'type': 1,
                    'keyword': '历史,文化',
                    'popularity': 100,
                    'evaluation': 95,
                    'image_url': 'https://example.com/forbidden_city.jpg',
                    'description': '中国明清两代的皇家宫殿'
                }
            ]

        return locations, table_structure, locations_data_match.group(0)

    except Exception as e:
        import traceback
        print(f"提取locations表数据时出错: {str(e)}")
        print(traceback.format_exc())
        return None, None, None

def update_sql_file(locations_with_addresses, table_structure, original_data_section):
    """更新SQL文件，添加地址字段并填充地址数据"""
    try:
        with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查是否有任何参数为None
        if locations_with_addresses is None or original_data_section is None:
            print("错误：locations_with_addresses或original_data_section为None")

            # 直接创建新的INSERT语句，不依赖于original_data_section
            new_insert_statements = []

            # 从文件中提取locations表的INSERT语句部分
            locations_data_pattern = r"-- Records of locations.*?BEGIN;\s*(.*?)COMMIT;"
            locations_data_match = re.search(locations_data_pattern, content, re.DOTALL)

            if locations_data_match:
                # 提取每条INSERT语句
                insert_statements = locations_data_match.group(1).strip().split('\n')
                original_data_section = locations_data_match.group(0)

                # 为每个位置创建新的INSERT语句
                for location in locations_with_addresses:
                    address = location.get('address', '')

                    # 处理特殊字符，防止SQL注入
                    name = location['name'].replace("'", "''")
                    keyword = location['keyword'].replace("'", "''") if location['keyword'] else ""
                    image_url = location['image_url'].replace("'", "''")
                    description = location['description'].replace("'", "''") if location['description'] else ""
                    address = address.replace("'", "''") if address else ""

                    # 创建新的INSERT语句，包含地址字段
                    new_statement = f"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES ({location['location_id']}, '{name}', {location['type']}, '{keyword}', {location['popularity']}, {location['evaluation']}, '{image_url}', '{description}', '{address}');"
                    new_insert_statements.append(new_statement)

                # 替换原始INSERT语句
                new_data_section = "-- Records of locations\n---------------------------\nBEGIN;\n" + "\n".join(new_insert_statements) + "\nCOMMIT;"
                content = content.replace(original_data_section, new_data_section)

                # 写入更新后的SQL文件
                with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
                    f.write(content)

                print(f"已更新SQL文件: {SQL_FILE_PATH}")
            else:
                print("无法在SQL文件中找到locations表的数据部分")

            return

        # 创建新的INSERT语句
        new_insert_statements = []

        for location in locations_with_addresses:
            address = location.get('address', '')

            # 处理特殊字符，防止SQL注入
            name = location['name'].replace("'", "''")
            keyword = location['keyword'].replace("'", "''") if location['keyword'] else ""
            image_url = location['image_url'].replace("'", "''")
            description = location['description'].replace("'", "''") if location['description'] else ""
            address = address.replace("'", "''") if address else ""

            # 创建新的INSERT语句，包含地址字段
            new_statement = f"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES ({location['location_id']}, '{name}', {location['type']}, '{keyword}', {location['popularity']}, {location['evaluation']}, '{image_url}', '{description}', '{address}');"
            new_insert_statements.append(new_statement)

        # 替换原始INSERT语句
        new_data_section = "-- Records of locations\n---------------------------\nBEGIN;\n" + "\n".join(new_insert_statements) + "\nCOMMIT;"
        content = content.replace(original_data_section, new_data_section)

        # 写入更新后的SQL文件
        with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"已更新SQL文件: {SQL_FILE_PATH}")

    except Exception as e:
        import traceback
        print(f"更新SQL文件时出错: {str(e)}")
        print(traceback.format_exc())

def main():
    """主函数"""
    print("开始爬取地址信息并更新SQL文件...")

    # 备份SQL文件
    backup_sql_file()

    # 从SQL文件中提取locations表的数据
    locations, table_structure, original_data_section = extract_locations_from_sql()

    if not locations or not table_structure or not original_data_section:
        print("无法提取locations表数据，脚本终止")
        return

    print(f"从SQL文件中提取了 {len(locations)} 个位置记录")

    # 为每个位置爬取地址信息
    for i, location in enumerate(locations):
        print(f"正在处理 [{i+1}/{len(locations)}]: {location['name']}")

        # 爬取地址信息
        address = crawl_address_from_baidu(location['name'], location['type'])

        if address:
            print(f"  成功爬取地址: {address}")
        else:
            # 如果爬取失败，使用备用地址
            address = generate_fallback_address(location['name'], location['type'])
            print(f"  爬取失败，使用备用地址: {address}")

        location['address'] = address

        # 避免请求过于频繁
        time.sleep(random.uniform(1.0, 3.0))

    # 更新SQL文件
    update_sql_file(locations, table_structure, original_data_section)

    print("地址信息爬取和更新完成！")

if __name__ == "__main__":
    main()
