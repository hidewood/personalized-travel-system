"""
测试图片API脚本 - 测试Unsplash、Pexels和DeepSeek API
"""
import os
import requests
import json
from dotenv import load_dotenv
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 加载环境变量
load_dotenv()

# 配置
UNSPLASH_API_KEY = os.getenv("UNSPLASH_API_KEY")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

def test_unsplash_api():
    """测试Unsplash API"""
    if not UNSPLASH_API_KEY or UNSPLASH_API_KEY == "your_unsplash_api_key":
        print("Unsplash API key not configured. Skipping test.")
        return False
        
    url = "https://api.unsplash.com/search/photos?query=beijing&per_page=1"
    headers = {
        "Authorization": f"Client-ID {UNSPLASH_API_KEY}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        if response.status_code == 200 and data.get('results') and len(data['results']) > 0:
            print("Unsplash API test successful!")
            print(f"Image URL: {data['results'][0]['urls']['regular']}")
            return True
        else:
            print(f"Unsplash API test failed. Status code: {response.status_code}")
            print(f"Response: {data}")
            return False
    except Exception as e:
        print(f"Error testing Unsplash API: {e}")
        return False

def test_pexels_api():
    """测试Pexels API"""
    if not PEXELS_API_KEY or PEXELS_API_KEY == "your_pexels_api_key":
        print("Pexels API key not configured. Skipping test.")
        return False
        
    url = "https://api.pexels.com/v1/search?query=beijing&per_page=1"
    headers = {
        "Authorization": PEXELS_API_KEY
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        if response.status_code == 200 and data.get('photos') and len(data['photos']) > 0:
            print("Pexels API test successful!")
            print(f"Image URL: {data['photos'][0]['src']['large']}")
            return True
        else:
            print(f"Pexels API test failed. Status code: {response.status_code}")
            print(f"Response: {data}")
            return False
    except Exception as e:
        print(f"Error testing Pexels API: {e}")
        return False

def test_deepseek_api():
    """测试DeepSeek API"""
    if not DEEPSEEK_API_KEY or DEEPSEEK_API_KEY == "your_deepseek_api_key":
        print("DeepSeek API key not configured. Skipping test.")
        return False
        
    url = "https://api.deepseek.com/v1/images/generations"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    
    data = {
        "prompt": "A high quality photograph of Beijing Forbidden City, realistic, detailed",
        "n": 1,
        "size": "1024x1024"
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()
        
        if response.status_code == 200 and 'data' in result and result['data']:
            print("DeepSeek API test successful!")
            print(f"Image URL: {result['data'][0]['url']}")
            return True
        else:
            print(f"DeepSeek API test failed. Status code: {response.status_code}")
            print(f"Response: {result}")
            return False
    except Exception as e:
        print(f"Error testing DeepSeek API: {e}")
        return False

def main():
    """主函数"""
    print("Testing image APIs...")
    print("\n1. Testing Unsplash API")
    unsplash_result = test_unsplash_api()
    
    print("\n2. Testing Pexels API")
    pexels_result = test_pexels_api()
    
    print("\n3. Testing DeepSeek API")
    deepseek_result = test_deepseek_api()
    
    print("\nSummary:")
    print(f"Unsplash API: {'✓' if unsplash_result else '✗'}")
    print(f"Pexels API: {'✓' if pexels_result else '✗'}")
    print(f"DeepSeek API: {'✓' if deepseek_result else '✗'}")
    
    if not (unsplash_result or pexels_result or deepseek_result):
        print("\nWarning: No API tests passed. Please check your API keys.")
        print("The script will use fallback images if no APIs are available.")
    else:
        print("\nAt least one API is working. You can proceed with updating location images.")

if __name__ == "__main__":
    main()
