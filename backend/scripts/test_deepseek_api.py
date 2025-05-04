"""
测试Deepseek API是否能正常工作
"""
import os
import requests
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# Deepseek API配置
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', 'your_api_key_here')
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

def test_deepseek_api():
    """测试Deepseek API是否能正常工作"""
    print(f"使用API密钥: {DEEPSEEK_API_KEY[:4]}...{DEEPSEEK_API_KEY[-4:]}")
    
    # 构建提示词
    prompt = "请为大学'清华大学'生成一段简短的描述，描述其特点和吸引力。关键词：综合。要求：不超过30个汉字，不要使用引号。"
    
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
        
        print("正在发送API请求...")
        
        # 发送请求
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
        
        # 解析响应
        print(f"API响应状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            description = result["choices"][0]["message"]["content"].strip()
            print(f"生成的描述: {description}")
            return True
        else:
            print(f"API请求失败: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"调用API时出错: {e}")
        return False

if __name__ == "__main__":
    print("开始测试Deepseek API...")
    test_deepseek_api()
    input("按任意键继续...")
