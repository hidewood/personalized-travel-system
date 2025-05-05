"""
使用高德地图API获取景点地址信息并更新SQL文件

此脚本使用高德地图API获取景点的真实地址信息，并更新database文件夹中的SQL文件，
为locations表中的address字段填充数据。

使用方法:
1. 安装必要的依赖: pip install requests
2. 运行脚本: python amap_location_addresses.py
"""

import os
import re
import time
import random
import json
import requests
import urllib.parse

# 数据库SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "database", "study_tour_system.sql")

# 高德地图API密钥
AMAP_KEY = "9ac93278af733b48f3c31aacb870082f"

# 日志文件路径
LOG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "amap_location_addresses.log")

# 缓存文件路径
CACHE_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "amap_location_addresses_cache.json")

def log_message(message, level="INFO"):
    """记录日志消息"""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    log_entry = f"[{timestamp}] [{level}] {message}\n"

    print(log_entry.strip())

    with open(LOG_FILE_PATH, "a", encoding="utf-8") as f:
        f.write(log_entry)

def load_cache():
    """加载缓存数据"""
    if os.path.exists(CACHE_FILE_PATH):
        try:
            with open(CACHE_FILE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            log_message(f"加载缓存文件失败: {str(e)}", "WARNING")
    return {}

def save_cache(cache):
    """保存缓存数据"""
    try:
        with open(CACHE_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
    except Exception as e:
        log_message(f"保存缓存文件失败: {str(e)}", "WARNING")

def backup_sql_file():
    """备份SQL文件"""
    try:
        backup_path = SQL_FILE_PATH + ".bak"
        with open(SQL_FILE_PATH, "r", encoding="utf-8") as src:
            with open(backup_path, "w", encoding="utf-8") as dst:
                dst.write(src.read())
        log_message(f"SQL文件已备份到: {backup_path}")
        return True
    except Exception as e:
        log_message(f"备份SQL文件失败: {str(e)}", "ERROR")
        return False

def get_address_from_amap(location_name, location_type):
    """
    使用高德地图API获取地址信息

    Args:
        location_name: 地点名称
        location_type: 地点类型 (0: 学校, 1: 景点)

    Returns:
        str: 地址信息，如果获取失败则返回None
    """
    try:
        # 构建查询关键词
        if location_type == 0:  # 学校
            keywords = f"{location_name} 大学"
            city = ""  # 不限制城市，全国搜索
        else:  # 景点
            # 尝试从名称中提取可能的城市信息
            city = ""
            for city_name in ["北京", "上海", "广州", "深圳", "杭州", "南京", "武汉", "成都", "重庆", "西安", "厦门", "天津"]:
                if city_name in location_name:
                    city = city_name
                    break

            keywords = f"{location_name} 景点 旅游"

        # 构建API请求URL
        url_params = {
            "keywords": keywords,
            "key": AMAP_KEY,
            "extensions": "all",  # 获取更详细的信息
            "output": "json",
            "offset": 5,  # 获取多个结果
        }

        if city:
            url_params["city"] = city

        url = f"https://restapi.amap.com/v3/place/text?{urllib.parse.urlencode(url_params)}"

        # 发送请求
        response = requests.get(url, timeout=10)
        data = response.json()

        # 检查响应状态
        if data.get("status") == "1" and data.get("pois") and len(data["pois"]) > 0:
            # 尝试找到最匹配的结果
            best_match = None
            best_score = 0

            for poi in data["pois"]:
                # 计算匹配分数
                score = 0

                # 名称完全匹配加高分
                if poi.get("name") == location_name:
                    score += 10
                # 名称包含加分
                elif location_name in poi.get("name", ""):
                    score += 5
                # 类型匹配加分
                if location_type == 0 and "教育" in poi.get("type", ""):
                    score += 3
                elif location_type == 1 and any(t in poi.get("type", "") for t in ["景点", "旅游", "文化", "公园", "博物馆"]):
                    score += 3

                # 更新最佳匹配
                if score > best_score:
                    best_score = score
                    best_match = poi

            # 如果没有找到好的匹配，使用第一个结果
            if not best_match:
                best_match = data["pois"][0]

            # 构建完整地址
            province = best_match.get("pname", "")
            city = best_match.get("cityname", "")
            district = best_match.get("adname", "")
            address = best_match.get("address", "")
            name = best_match.get("name", "")

            # 组合完整地址
            full_address = ""
            if province and province != city:
                full_address += province
            if city:
                full_address += city
            if district and district != city:
                full_address += district
            if address:
                full_address += address

            # 确保地址包含地点名称
            if name and name != location_name and location_name not in full_address:
                full_address += f" {location_name}"
            elif not full_address and name:
                full_address = f"{province}{city}{district} {name}"

            # 如果地址为空，使用POI的位置描述
            if not full_address.strip():
                full_address = f"{province}{city}{district} {location_name}"

            log_message(f"从高德地图API获取地址成功: {location_name} -> {full_address}")
            return full_address
        else:
            log_message(f"从高德地图API获取地址失败: {location_name}, 状态: {data.get('status')}, 信息: {data.get('info')}", "WARNING")
            return None
    except Exception as e:
        log_message(f"调用高德地图API出错: {str(e)}", "ERROR")
        return None

def generate_fallback_address(location_name, location_type):
    """
    生成备用地址（当API请求失败时使用）

    Args:
        location_name: 位置名称
        location_type: 位置类型 (0: 学校, 1: 景点)

    Returns:
        str: 地址信息
    """
    # 大学所在城市映射
    university_addresses = {
        "清华大学": "北京市海淀区清华园1号",
        "北京大学": "北京市海淀区颐和园路5号",
        "浙江大学": "浙江省杭州市西湖区余杭塘路866号",
        "上海交通大学": "上海市闵行区东川路800号",
        "复旦大学": "上海市杨浦区邯郸路220号",
        "南京大学": "江苏省南京市栖霞区仙林大道163号",
        "中国科学技术大学": "安徽省合肥市包河区金寨路96号",
        "华中科技大学": "湖北省武汉市洪山区珞喻路1037号",
        "武汉大学": "湖北省武汉市武昌区珞珈山16号",
        "西安交通大学": "陕西省西安市碑林区咸宁西路28号",
        "中山大学": "广东省广州市海珠区新港西路135号",
        "四川大学": "四川省成都市武侯区望江路29号",
        "哈尔滨工业大学": "黑龙江省哈尔滨市南岗区西大直街92号",
        "北京航空航天大学": "北京市海淀区学院路37号",
        "东南大学": "江苏省南京市江宁区东南大学路2号",
        "北京理工大学": "北京市海淀区中关村南大街5号",
        "同济大学": "上海市杨浦区四平路1239号",
        "中国人民大学": "北京市海淀区中关村大街59号",
        "北京师范大学": "北京市海淀区新街口外大街19号",
        "南开大学": "天津市南开区卫津路94号"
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

    # 检查预定义地址
    if location_type == 0:  # 学校
        if location_name in university_addresses:
            return university_addresses[location_name]
    else:  # 景点
        if location_name in attraction_addresses:
            return attraction_addresses[location_name]

    # 如果没有预定义地址，返回None，让调用者处理
    return None

def extract_locations_from_sql():
    """从SQL文件中提取locations表的数据"""
    try:
        with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()

        log_message("成功读取SQL文件")

        # 提取locations表的INSERT语句
        # 新的SQL文件格式
        locations_data_pattern = r"-- ----------------------------\s*-- Table structure for locations.*?BEGIN;\s*(.*?)COMMIT;"
        locations_data_match = re.search(locations_data_pattern, content, re.DOTALL)

        if not locations_data_match:
            log_message("无法找到locations表数据部分，尝试其他模式...", "WARNING")
            # 尝试其他可能的模式
            locations_data_pattern = r"-- Table structure for locations.*?BEGIN;\s*(.*?)COMMIT;"
            locations_data_match = re.search(locations_data_pattern, content, re.DOTALL)

            if not locations_data_match:
                log_message("仍然无法找到locations表数据部分", "ERROR")
                return None, None

        data_section = locations_data_match.group(1).strip()
        log_message(f"找到locations表数据部分，长度: {len(data_section)}")

        if not data_section:
            log_message("locations表数据部分为空", "WARNING")
            return [], locations_data_match.group(0)

        # 提取每条INSERT语句
        insert_statements = data_section.split('\n')
        log_message(f"找到 {len(insert_statements)} 条INSERT语句")

        # 尝试不同的INSERT语句模式
        insert_patterns = [
            r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`\) VALUES \((\d+), '([^']+)', (\d+), '([^']*)', (\d+), (\d+), '([^']+)', '([^']*)', '([^']*)'\);",
            r"INSERT INTO `locations` VALUES \((\d+), '([^']+)', (\d+), '([^']*)', (\d+), (\d+), '([^']+)', '([^']*)', '([^']*)'\);"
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
                    location_id, name, type_id, keyword, popularity, evaluation, image_url, description, address = match.groups()
                    locations.append({
                        'location_id': int(location_id),
                        'name': name,
                        'type': int(type_id),
                        'keyword': keyword,
                        'popularity': int(popularity),
                        'evaluation': int(evaluation),
                        'image_url': image_url,
                        'description': description,
                        'address': address
                    })
                    matched = True
                    matched_count += 1
                    break

            if not matched:
                log_message(f"无法匹配INSERT语句: {statement[:100]}...", "WARNING")

        log_message(f"成功匹配 {matched_count} 条INSERT语句")
        return locations, locations_data_match.group(0)

    except Exception as e:
        log_message(f"提取locations表数据时出错: {str(e)}", "ERROR")
        return None, None

def update_sql_file(locations_with_addresses, original_data_section):
    """更新SQL文件，添加地址字段并填充地址数据"""
    try:
        with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()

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

        # 替换原始INSERT语句部分
        # 保留BEGIN和COMMIT
        begin_index = original_data_section.find("BEGIN;")
        if begin_index != -1:
            begin_part = original_data_section[:begin_index + len("BEGIN;")]
            new_data_section = begin_part + "\n" + "\n".join(new_insert_statements) + "\nCOMMIT;"
        else:
            new_data_section = "BEGIN;\n" + "\n".join(new_insert_statements) + "\nCOMMIT;"

        content = content.replace(original_data_section, new_data_section)

        # 写入更新后的SQL文件
        with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
            f.write(content)

        log_message(f"已更新SQL文件: {SQL_FILE_PATH}")

    except Exception as e:
        log_message(f"更新SQL文件时出错: {str(e)}", "ERROR")

def main():
    """主函数"""
    log_message("开始使用高德地图API获取地址信息并更新SQL文件...")

    # 备份SQL文件
    if not backup_sql_file():
        log_message("备份SQL文件失败，脚本终止", "ERROR")
        return

    # 从SQL文件中提取locations表的数据
    locations, original_data_section = extract_locations_from_sql()

    if not locations or not original_data_section:
        log_message("无法提取locations表数据，脚本终止", "ERROR")
        return

    log_message(f"从SQL文件中提取了 {len(locations)} 个位置记录")

    # 加载缓存
    cache = load_cache()

    # 清空缓存，强制重新获取所有地址
    cache = {}
    log_message("已清空缓存，将重新获取所有地址信息")

    # 为每个位置获取地址信息
    for i, location in enumerate(locations):
        location_id = location['location_id']
        location_name = location['name']
        location_type = location['type']
        current_address = location['address']

        log_message(f"正在处理 [{i+1}/{len(locations)}]: {location_name}")

        # 首先检查缓存
        cache_key = f"{location_name}_{location_type}"
        if cache_key in cache:
            address = cache[cache_key]
            log_message(f"  从缓存获取地址: {address}")
        else:
            # 尝试从高德地图API获取地址
            address = get_address_from_amap(location_name, location_type)

            # 如果API获取失败，使用备用地址
            if not address:
                address = generate_fallback_address(location_name, location_type)
                if address:
                    log_message(f"  使用备用地址: {address}")
                else:
                    log_message(f"  无法获取地址，保持原地址", "WARNING")
                    address = current_address

            # 保存到缓存
            cache[cache_key] = address
            save_cache(cache)

        # 更新地址
        if address:
            # 如果当前已有地址，记录变更
            if current_address and current_address.strip():
                log_message(f"  地址变更: {current_address} -> {address}")
            else:
                log_message(f"  新增地址: {address}")

            location['address'] = address

        # 避免请求过于频繁，使用随机延迟
        if i < len(locations) - 1:
            delay = random.uniform(0.5, 1.5)
            log_message(f"  等待 {delay:.2f} 秒...")
            time.sleep(delay)

    # 更新SQL文件
    update_sql_file(locations, original_data_section)

    log_message("地址信息获取和更新完成！")

if __name__ == "__main__":
    main()
