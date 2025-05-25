"""
火山方舟豆包大模型服务
实现文生图功能
"""

import requests
import json
import time
import base64
from typing import List, Dict, Any
from config.ai_config import AIConfig


class DoubaoService:
    """火山方舟豆包大模型服务类"""
    
    def __init__(self):
        self.config = AIConfig.DOUBAO_CONFIG
        self.api_key = self.config['api_key']
        self.base_url = self.config['base_url']
        self.model = self.config['image_model']
    
    def generate_image(self, prompt: str, size: str = "1024x1024", style: str = "realistic", count: int = 1) -> List[Dict[str, Any]]:
        """
        生成图片
        
        Args:
            prompt: 图片描述
            size: 图片尺寸 (如 "1024x1024")
            style: 图片风格
            count: 生成数量
            
        Returns:
            生成的图片列表
        """
        try:
            # 解析尺寸
            width, height = map(int, size.split('x'))
            
            # 构建请求头
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            # 根据火山方舟API文档构建请求体
            request_data = {
                "model": self.model,
                "prompt": prompt,
                "n": count,
                "size": f"{width}x{height}",
                "response_format": "url",
                "style": style
            }
            
            print(f"发送到火山方舟API的请求: {request_data}")
            
            # 发送请求
            response = requests.post(
                f"{self.base_url}/images/generations",
                headers=headers,
                json=request_data,
                timeout=60
            )
            
            print(f"火山方舟API响应状态码: {response.status_code}")
            print(f"火山方舟API响应内容: {response.text}")
            
            if response.status_code == 200:
                result = response.json()
                
                # 解析响应
                images = []
                if 'data' in result:
                    for item in result['data']:
                        if 'url' in item:
                            images.append({
                                'url': item['url'],
                                'width': width,
                                'height': height,
                                'style': style,
                                'provider': 'doubao'
                            })
                        elif 'b64_json' in item:
                            # 如果返回的是base64编码的图片
                            images.append({
                                'url': f"data:image/png;base64,{item['b64_json']}",
                                'width': width,
                                'height': height,
                                'style': style,
                                'provider': 'doubao'
                            })
                
                return images
            else:
                print(f"火山方舟API调用失败: {response.status_code} - {response.text}")
                raise Exception(f"API调用失败: {response.status_code}")
                
        except Exception as e:
            print(f"火山方舟API调用异常: {str(e)}")
            raise e
    
    def enhance_prompt(self, prompt: str, style: str = "realistic") -> str:
        """
        增强提示词
        
        Args:
            prompt: 原始提示词
            style: 图片风格
            
        Returns:
            增强后的提示词
        """
        # 根据风格添加相应的提示词
        style_prompts = {
            "realistic": "photorealistic, high quality, detailed, 8k resolution",
            "artistic": "artistic, creative, beautiful composition, masterpiece",
            "cartoon": "cartoon style, colorful, cute, animated",
            "anime": "anime style, manga, japanese animation",
            "oil_painting": "oil painting style, classical art, brush strokes",
            "watercolor": "watercolor painting, soft colors, artistic"
        }
        
        style_suffix = style_prompts.get(style, style_prompts["realistic"])
        
        # 组合提示词
        enhanced_prompt = f"{prompt}, {style_suffix}"
        
        return enhanced_prompt
    
    def is_available(self) -> bool:
        """
        检查服务是否可用
        
        Returns:
            是否可用
        """
        return bool(self.api_key)
    
    def test_connection(self) -> bool:
        """
        测试API连接
        
        Returns:
            连接是否成功
        """
        try:
            # 发送一个简单的测试请求
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            # 使用最小的请求进行测试
            test_data = {
                "model": self.model,
                "prompt": "test",
                "n": 1,
                "size": "256x256"
            }
            
            response = requests.post(
                f"{self.base_url}/images/generations",
                headers=headers,
                json=test_data,
                timeout=10
            )
            
            return response.status_code in [200, 400]  # 400也算连接成功，只是参数问题
            
        except Exception as e:
            print(f"火山方舟API连接测试失败: {str(e)}")
            return False


def create_doubao_service() -> DoubaoService:
    """
    创建火山方舟服务实例
    
    Returns:
        DoubaoService实例
    """
    return DoubaoService()
