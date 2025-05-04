"""
使用deepseek API为locations表中的景点生成描述
"""
import os
import re
import sys
import json
import requests
from dotenv import load_dotenv

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

# SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                            'src', 'main', 'resources', 'database', 'study_tour_system.sql')

# Deepseek API配置
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', 'sk-7c913c2f273a440badf26bb4656dc332')
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

# 已经有个性化描述的地点ID
ALREADY_DESCRIBED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 123, 133, 148, 149, 163, 188, 192, 193, 199]

def call_deepseek_api(location_name, location_type, keyword):
    """
    调用deepseek API生成地点描述

    Args:
        location_name: 地点名称
        location_type: 地点类型（0: 教育类, 1: 景点类）
        keyword: 地点关键词

    Returns:
        生成的描述文本，限制在30字以内
    """
    # 构建提示词
    type_text = "大学" if location_type == 0 else "旅游景点"
    prompt = f"请为{type_text}'{location_name}'生成一段简短的描述，描述其特点和吸引力。关键词：{keyword}。要求：不超过30个汉字，不要使用引号。"

    try:
        # 构建API请求
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
        }

        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "你是一个专业的旅游和教育顾问，擅长撰写简洁有吸引力的地点描述。"},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 100,
            "temperature": 0.7
        }

        print(f"正在为 {location_name} 生成描述...")

        # 发送请求
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)

        # 解析响应
        if response.status_code == 200:
            result = response.json()
            description = result["choices"][0]["message"]["content"].strip()

            # 确保描述不超过30个字
            if len(description) > 30:
                description = description[:30]

            print(f"生成的描述: {description}")
            return description
        else:
            print(f"API请求失败: {response.status_code} - {response.text}")
            return generate_fallback_description(location_name, location_type, keyword)

    except Exception as e:
        print(f"调用API时出错: {e}")
        return generate_fallback_description(location_name, location_type, keyword)

def generate_fallback_description(location_name, location_type, keyword):
    """
    当API调用失败时，生成备用描述
    """
    if location_type == 0:  # 教育类
        descriptions = {
            "综合": "综合性高等学府，学科齐全，师资力量雄厚。",
            "理工": "理工科特色鲜明，科研实力强，就业前景好。",
            "师范": "师范类高校，教育特色突出，环境优美。",
            "农业": "农业特色高校，学科优势明显，科研成果丰富。",
            "林业": "林业特色高校，生态环境优美，专业特色鲜明。"
        }
        return descriptions.get(keyword, "知名高等学府，环境优美，学术氛围浓厚。")
    else:  # 景点类
        descriptions = {
            "风景区": "自然风光秀丽，景色宜人，是休闲游玩好去处。",
            "公园": "环境优美，绿树成荫，是休闲放松的好地方。",
            "博物馆": "藏品丰富，展示精美，具有重要文化价值。",
            "文物古迹": "历史悠久，文化底蕴深厚，建筑风格独特。",
            "旅游景点": "特色鲜明，游客众多，是著名旅游胜地。",
            "寺庙": "历史悠久，建筑精美，文化氛围浓厚。",
            "游乐园": "设施丰富，娱乐项目多样，适合全家游玩。",
            "动物园": "动物种类丰富，环境优美，科普价值高。",
            "植物园": "植物种类繁多，环境优美，科研价值高。",
            "教堂": "建筑风格独特，历史悠久，文化价值高。"
        }
        return descriptions.get(keyword, "著名旅游景点，风景优美，文化底蕴深厚。")

def extract_locations_from_sql():
    """从SQL文件中提取需要生成描述的地点信息"""
    # 读取SQL文件内容
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        sql_content = f.read()

    # 提取所有locations表的INSERT语句
    locations = []

    # 提取教育类地点
    pattern = r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`.*?\) VALUES \((\d+), '([^']+)', 0, '([^']+)', (\d+), (\d+).*?\);"
    for match in re.finditer(pattern, sql_content):
        location_id = int(match.group(1))
        name = match.group(2)
        keyword = match.group(3)

        # 如果地点ID不在已描述列表中，添加到待处理列表
        if location_id not in ALREADY_DESCRIBED:
            locations.append((location_id, name, 0, keyword))

    # 提取景点类地点
    pattern = r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`.*?\) VALUES \((\d+), '([^']+)', 1, '([^']+)', (\d+), (\d+).*?\);"
    for match in re.finditer(pattern, sql_content):
        location_id = int(match.group(1))
        name = match.group(2)
        keyword = match.group(3)

        # 如果地点ID不在已描述列表中，添加到待处理列表
        if location_id not in ALREADY_DESCRIBED:
            locations.append((location_id, name, 1, keyword))

    return locations

def update_sql_file_with_descriptions(descriptions):
    """使用生成的描述更新SQL文件"""
    # 读取SQL文件内容
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        sql_content = f.read()

    # 更新描述
    updated_content = sql_content

    for location_id, description in descriptions.items():
        # 查找对应的INSERT语句
        pattern = rf"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`.*?\) VALUES \({location_id}, '([^']+)', (\d+), '([^']+)', (\d+), (\d+).*?\);"
        replacement = rf"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '\1', \2, '\3', \4, \5, '/uploads/locations/{location_id}_\1.jpg', '{description}');"

        # 更新SQL内容
        updated_content = re.sub(pattern, replacement, updated_content)

    # 写回SQL文件
    with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
        f.write(updated_content)

    print(f"SQL文件已更新，添加了 {len(descriptions)} 个地点的描述")

def main():
    """主函数"""
    print("开始使用deepseek API为locations表中的景点生成描述...")

    # 提取需要生成描述的地点信息
    locations = extract_locations_from_sql()
    print(f"找到 {len(locations)} 个需要生成描述的地点")

    # 生成描述
    descriptions = {}
    for location_id, name, location_type, keyword in locations:
        description = call_deepseek_api(name, location_type, keyword)
        descriptions[location_id] = description

    # 更新SQL文件
    update_sql_file_with_descriptions(descriptions)

    print("更新完成！")

if __name__ == "__main__":
    main()
    input("按任意键继续...")
