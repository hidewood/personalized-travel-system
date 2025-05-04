"""
更新locations表中的image_url和description，并生成图片
"""
import os
import sys
from dotenv import load_dotenv
from update_locations_with_deepseek import update_sql_file
from generate_location_images import main as generate_images_main

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

def main():
    """主函数"""
    print("开始更新locations表中的image_url和description，并生成图片...")
    
    # 更新SQL文件
    update_sql_file()
    
    # 生成图片
    generate_images_main()
    
    print("更新和生成完成！")

if __name__ == "__main__":
    main()
    input("按任意键继续...")
