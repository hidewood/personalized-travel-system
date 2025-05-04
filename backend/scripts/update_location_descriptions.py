"""
使用更个性化的描述更新locations表中的景点描述
"""
import os
import re
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# SQL文件路径
SQL_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 
                            'src', 'main', 'resources', 'database', 'study_tour_system.sql')

# 更个性化的景点描述
BETTER_DESCRIPTIONS = {
    # 教育类地点
    3: "中国顶尖学府之一，校园风景如画，学科设置全面。",
    4: "工科强校，科研实力雄厚，校园环境现代化。",
    5: "百年名校，人文底蕴深厚，培养了众多杰出人才。",
    6: "历史悠久的综合性大学，紫金山下，钟灵毓秀。",
    7: "中国科学院直属高校，科研实力强，学风严谨。",
    8: "华中地区顶尖高校，工科实力突出，校园宽广。",
    9: "湖北名校，环境优美，樱花盛开时美不胜收。",
    10: "西部工科强校，学科齐全，培养了众多工程人才。",
    
    # 景点类地点
    101: "北京著名历史文化景区，荷花盛开，古迹众多。",
    102: "自然生态环境优美，近距离观赏野生动物的乐园。",
    103: "北京著名公园，春季樱花盛开，景色宜人。",
    104: "皇家园林，建筑精美，湖光山色相映成趣。",
    105: "明清皇家祭天场所，建筑宏伟壮观，历史悠久。",
    106: "清代王府，保存完好，展示皇室生活的窗口。",
    107: "北京郊区水乡古镇，夜景迷人，长城脚下好去处。",
    108: "中国规模最大的博物馆，藏品丰富多样。",
    109: "中国最大的古代宫殿建筑群，历史文化价值极高。",
    110: "水系景观优美，绿树成荫，休闲好去处。",
    111: "以《红楼梦》为主题的文化园，古典园林风格。",
    112: "万里长城最著名的段落，历史悠久，气势磅礴。",
    113: "植物种类繁多，环境优美，科研价值高。",
    114: "北京西郊自然风景区，登高望远，景色壮观。",
    115: "明朝十三位皇帝陵墓，建筑宏伟，历史厚重。",
    116: "工厂改建的艺术区，现代艺术与工业风完美结合。",
    117: "抗战历史见证地，石桥古朴，历史意义深远。",
    118: "北京西南郊自然保护区，森林覆盖率高，空气清新。",
    119: "展示北京历史文化的综合性博物馆，藏品丰富。",
    120: "北京郊区湖泊公园，水域宽广，环境幽静。",
    123: "上海标志性景点，殖民建筑与现代摩天大楼交相辉映。",
    133: "迪士尼乐园配套商业区，购物餐饮娱乐一应俱全。",
    148: "广州地标建筑，登高可俯瞰珠江两岸美景。",
    149: "广州最著名的山岳型风景区，植被丰富，景色优美。",
    163: "全球熊猫保护研究中心，可近距离观赏国宝熊猫。",
    188: "杭州著名景点，湖光山色，十景闻名，美不胜收。",
    192: "武汉地标建筑，俯瞰长江，诗情画意。",
    193: "重庆特色景点，吊脚楼建筑群，夜景璀璨。",
    199: "厦门著名景点，欧式建筑，钢琴之岛，文艺气息浓厚。"
}

def update_sql_file():
    """更新SQL文件中的locations表记录"""
    # 读取SQL文件内容
    with open(SQL_FILE_PATH, 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 更新描述
    updated_content = sql_content
    
    # 更新教育类地点描述
    for location_id, description in BETTER_DESCRIPTIONS.items():
        if location_id <= 100:  # 教育类地点
            # 查找对应的INSERT语句
            pattern = rf"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`\) VALUES \({location_id}, '([^']+)', 0, '([^']+)', (\d+), (\d+), '([^']+)', '([^']+)'\);"
            replacement = rf"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '\1', 0, '\2', \3, \4, '\5', '{description}');"
            
            # 如果没有找到带description的INSERT语句，尝试查找不带description的INSERT语句
            if not re.search(pattern, updated_content):
                pattern = rf"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`\) VALUES \({location_id}, '([^']+)', 0, '([^']+)', (\d+), (\d+)\);"
                replacement = rf"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '\1', 0, '\2', \3, \4, '/uploads/locations/{location_id}_\1.jpg', '{description}');"
            
            updated_content = re.sub(pattern, replacement, updated_content)
    
    # 更新景点类地点描述
    for location_id, description in BETTER_DESCRIPTIONS.items():
        if location_id > 100:  # 景点类地点
            # 查找对应的INSERT语句
            pattern = rf"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`\) VALUES \({location_id}, '([^']+)', 1, '([^']+)', (\d+), (\d+), '([^']+)', '([^']+)'\);"
            replacement = rf"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '\1', 1, '\2', \3, \4, '\5', '{description}');"
            
            # 如果没有找到带description的INSERT语句，尝试查找不带description的INSERT语句
            if not re.search(pattern, updated_content):
                pattern = rf"INSERT INTO `locations` \(`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`\) VALUES \({location_id}, '([^']+)', 1, '([^']+)', (\d+), (\d+)\);"
                replacement = rf"INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`) VALUES ({location_id}, '\1', 1, '\2', \3, \4, '/uploads/locations/{location_id}_\1.jpg', '{description}');"
            
            updated_content = re.sub(pattern, replacement, updated_content)
    
    # 写回SQL文件
    with open(SQL_FILE_PATH, 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    print("SQL文件已更新，添加了更个性化的景点描述")

def main():
    """主函数"""
    print("开始更新locations表中的景点描述...")
    
    # 更新SQL文件
    update_sql_file()
    
    print("更新完成！")

if __name__ == "__main__":
    main()
    input("按任意键继续...")
