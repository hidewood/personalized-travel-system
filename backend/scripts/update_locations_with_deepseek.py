"""
使用deepseek API更新locations表中的image_url和description
"""
import os
import sys
import re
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
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', 'your_api_key_here')
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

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
        
        # 发送请求
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
        
        # 解析响应
        if response.status_code == 200:
            result = response.json()
            description = result["choices"][0]["message"]["content"].strip()
            
            # 确保描述不超过30个字
            if len(description) > 30:
                description = description[:30]
            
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

def update_sql_file():
    """更新SQL文件中的locations表记录"""
    # 读取SQL文件内容
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 查找locations表的INSERT语句
    insert_pattern = r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`\) VALUES \((\d+), '([^']+)', (\d+), '([^']+)', (\d+), (\d+)\);"
    
    # 记录处理的数量
    processed_count = 0
    
    # 替换为包含image_url和description的INSERT语句
    def replace_insert(match):
        nonlocal processed_count
        location_id = int(match.group(1))
        name = match.group(2)
        location_type = int(match.group(3))
        keyword = match.group(4)
        popularity = match.group(5)
        evaluation = match.group(6)
        
        # 生成image_url
        image_url = f"/uploads/locations/{location_id}_{name}.jpg"
        
        # 调用deepseek API生成描述
        print(f"正在为 {name} (ID: {location_id}) 生成描述...")
        description = call_deepseek_api(name, location_type, keyword)
        
        processed_count += 1
        
        # 返回更新后的INSERT语句
        return f"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '{name}', {location_type}, '{keyword}', {popularity}, {evaluation}, '{image_url}', '{description}');"
    
    # 替换SQL内容
    updated_sql_content = re.sub(insert_pattern, replace_insert, sql_content)
    
    # 写回SQL文件
    with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
        f.write(updated_sql_content)
    
    print(f"SQL文件已更新，处理了 {processed_count} 条记录")

def main():
    """主函数"""
    print("开始更新locations表中的image_url和description...")
    
    # 检查API密钥
    if DEEPSEEK_API_KEY == 'your_api_key_here':
        print("警告: 未设置DEEPSEEK_API_KEY环境变量，将使用备用描述生成方法")
    
    # 更新SQL文件
    update_sql_file()
    
    print("更新完成！")

if __name__ == "__main__":
    main()
