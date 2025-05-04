"""
生成地点数据，包括图片URL和描述
"""
import os
import sys
import re
import pymysql
from dotenv import load_dotenv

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

# SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 
                            'src', 'main', 'resources', 'database', 'study_tour_system.sql')

# 生成的描述
DESCRIPTIONS = {
    # 教育类地点(type=0)的描述
    0: {
        1: "中国顶尖学府，理工科实力雄厚，校园环境优美。",
        2: "百年名校，人文底蕴深厚，培养了众多杰出人才。",
        3: "综合性研究型大学，科研实力强，校园风景如画。",
        4: "工科强校，学科齐全，拥有现代化教学设施。",
        5: "中国历史最悠久的高等学府之一，学术氛围浓厚。",
        6: "历史悠久的综合性大学，人文社科实力突出。",
        7: "中国顶尖理工科大学，科研实力雄厚。",
        8: "综合性研究型大学，工科实力强劲。",
        9: "百年名校，人文底蕴深厚，校园环境优美。",
        10: "工科强校，学科齐全，培养了众多杰出人才。",
        11: "南方重点高校，学科设置全面，环境优美。",
        12: "西部地区顶尖高校，学科齐全，校园宽广。",
        13: "工科强校，科研实力雄厚，校园环境现代化。",
        14: "航空航天特色鲜明，科研实力强劲。",
        15: "历史悠久的工科强校，校园环境优美。",
        16: "军工背景深厚，理工科实力突出。",
        17: "建筑学科闻名全国，校园建筑风格独特。",
        18: "人文社科实力雄厚，培养了众多政界精英。",
        19: "教师教育领域的领军高校，人文底蕴深厚。",
        20: "历史悠久的综合性大学，学术氛围浓厚。",
    },
    # 景点类地点(type=1)的描述
    1: {
        101: "北京著名景点，湖光山色，古迹众多。",
        102: "自然生态环境优美，动物种类丰富多样。",
        103: "北京著名公园，春季樱花盛开，景色宜人。",
        104: "皇家园林，建筑精美，湖光山色相映成趣。",
        105: "明清皇家祭天场所，建筑宏伟壮观。",
        106: "清代王府，保存完好，展示皇室生活。",
        107: "北京郊区水乡古镇，夜景迷人。",
        108: "中国规模最大的博物馆，藏品丰富。",
        109: "中国最大的古代宫殿建筑群，历史悠久。",
        110: "水系景观优美，绿树成荫，休闲好去处。",
        111: "仿照《红楼梦》中大观园建造，古色古香。",
        112: "万里长城的精华段，历史悠久，景色壮观。",
        113: "植物种类丰富，环境优美，科普价值高。",
        114: "登山胜地，视野开阔，可俯瞰北京城。",
        115: "明朝皇陵，建筑宏伟，历史文化价值高。",
        116: "现代艺术区，创意氛围浓厚，展览丰富。",
        117: "抗战纪念地，历史意义重大，建筑独特。",
        118: "自然环境优美，空气清新，休闲好去处。",
        119: "现代化博物馆，展示北京历史文化。",
        120: "湖光山色，环境优美，休闲度假胜地。",
    }
}

def generate_image_url(location_id, name):
    """生成图片URL"""
    # 将中文名称转换为拼音或英文（简化处理，实际应用中可能需要更复杂的转换）
    safe_name = re.sub(r'[^\w\s]', '', name)  # 移除特殊字符
    safe_name = safe_name.replace(' ', '_')  # 空格替换为下划线
    
    # 格式化为"location_id_name.jpg"
    image_url = f"/uploads/locations/{location_id}_{safe_name}.jpg"
    
    return image_url

def generate_description(location_id, location_type):
    """生成描述"""
    # 如果有预定义的描述，使用预定义的描述
    if location_type in DESCRIPTIONS and location_id in DESCRIPTIONS[location_type]:
        return DESCRIPTIONS[location_type][location_id]
    
    # 否则，根据类型生成通用描述
    if location_type == 0:  # 教育类
        return "知名高等学府，环境优美，学术氛围浓厚，培养了众多人才。"
    else:  # 景点类
        return "著名旅游景点，风景优美，文化底蕴深厚，吸引众多游客。"

def update_sql_file():
    """更新SQL文件中的locations表数据"""
    # 读取SQL文件内容
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 查找locations表的INSERT语句
    insert_pattern = r"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`\) VALUES \((\d+), '([^']+)', (\d+), '([^']+)', (\d+), (\d+)\);"
    
    # 替换为包含image_url和description的INSERT语句
    def replace_insert(match):
        location_id = int(match.group(1))
        name = match.group(2)
        location_type = int(match.group(3))
        keyword = match.group(4)
        popularity = match.group(5)
        evaluation = match.group(6)
        
        image_url = generate_image_url(location_id, name)
        description = generate_description(location_id, location_type)
        
        return f"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '{name}', {location_type}, '{keyword}', {popularity}, {evaluation}, '{image_url}', '{description}');"
    
    updated_sql_content = re.sub(insert_pattern, replace_insert, sql_content)
    
    # 写回SQL文件
    with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
        f.write(updated_sql_content)
    
    print(f"SQL文件已更新: {SQL_FILE_PATH}")

def main():
    """主函数"""
    print("开始生成地点数据...")
    update_sql_file()
    print("地点数据生成完成！")

if __name__ == "__main__":
    main()
