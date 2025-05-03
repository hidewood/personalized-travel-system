"""
AI服务
封装对外部AI大模型API的调用
"""
import json
import hashlib
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
# 导入配置
# 由于导入路径问题，我们直接在这里定义配置常量
# 在实际部署时，应该从配置文件中导入

# DeepSeek配置
DEEPSEEK_API_KEY = 'sk-a75b0124319e4921897613653a69c91a'  # 您提供的API密钥
DEEPSEEK_MODEL = 'deepseek-chat'  # DeepSeek的模型名称 - 根据测试确认的可用模型
DEEPSEEK_API_BASE = 'https://api.deepseek.com/v1'  # DeepSeek API基础URL
DEEPSEEK_TEMPERATURE = 0.7
DEEPSEEK_MAX_TOKENS = 1000
DEEPSEEK_STREAM = False  # 是否使用流式响应

# OpenAI配置（保留但不使用）
OPENAI_API_KEY = ''
OPENAI_MODEL = 'gpt-3.5-turbo'
OPENAI_TEMPERATURE = 0.7
OPENAI_MAX_TOKENS = 1000

# 百度文心一言配置（保留但不使用）
BAIDU_API_KEY = ''
BAIDU_SECRET_KEY = ''
BAIDU_MODEL = 'ERNIE-Bot-4'

# 通用配置
DEFAULT_PROVIDER = 'deepseek'  # 默认使用DeepSeek
ENABLE_CACHE = False  # 暂时禁用缓存，避免数据库问题
CACHE_EXPIRATION = 3600  # 缓存过期时间（秒）

from utils.database import db

class AICache(db.Model):
    """AI请求缓存模型"""
    __tablename__ = 'ai_cache'

    id = db.Column(db.Integer, primary_key=True)
    request_hash = db.Column(db.String(64), unique=True, nullable=False)
    response = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    expires_at = db.Column(db.DateTime, nullable=False)

class AIService:
    """AI服务类，封装对外部AI大模型API的调用"""

    def __init__(self, provider=None):
        """
        初始化AI服务

        Args:
            provider: AI提供商，可选值：'deepseek', 'openai', 'baidu'，默认使用配置中的DEFAULT_PROVIDER
        """
        self.provider = provider or DEFAULT_PROVIDER

        # 初始化百度文心一言访问令牌（如果需要）
        self.baidu_access_token = None
        if self.provider == 'baidu' and BAIDU_API_KEY and BAIDU_SECRET_KEY:
            self._get_baidu_access_token()

    def _get_baidu_access_token(self):
        """获取百度文心一言访问令牌"""
        url = "https://aip.baidubce.com/oauth/2.0/token"
        params = {
            "grant_type": "client_credentials",
            "client_id": BAIDU_API_KEY,
            "client_secret": BAIDU_SECRET_KEY
        }
        response = requests.post(url, params=params)
        if response.status_code == 200:
            result = response.json()
            self.baidu_access_token = result.get("access_token")
            return self.baidu_access_token
        return None

    def _get_cache(self, request_data: Dict) -> Optional[str]:
        """
        从缓存中获取响应

        Args:
            request_data: 请求数据

        Returns:
            缓存的响应，如果没有缓存则返回None
        """
        if not ENABLE_CACHE:
            return None

        # 计算请求数据的哈希值
        request_hash = hashlib.md5(json.dumps(request_data, sort_keys=True).encode()).hexdigest()

        # 查询缓存
        cache = AICache.query.filter_by(request_hash=request_hash).first()

        # 如果缓存存在且未过期，返回缓存的响应
        if cache and cache.expires_at > datetime.now():
            return cache.response

        return None

    def _set_cache(self, request_data: Dict, response: str) -> None:
        """
        将响应存入缓存

        Args:
            request_data: 请求数据
            response: 响应数据
        """
        if not ENABLE_CACHE:
            return

        # 计算请求数据的哈希值
        request_hash = hashlib.md5(json.dumps(request_data, sort_keys=True).encode()).hexdigest()

        # 计算过期时间 - 使用MySQL兼容的方式
        expires_at = datetime.now() + timedelta(seconds=CACHE_EXPIRATION)

        # 查询是否已存在缓存
        cache = AICache.query.filter_by(request_hash=request_hash).first()

        if cache:
            # 更新缓存
            cache.response = response
            cache.expires_at = expires_at
        else:
            # 创建新缓存
            cache = AICache(
                request_hash=request_hash,
                response=response,
                expires_at=expires_at
            )
            db.session.add(cache)

        db.session.commit()

    def generate_text(self, prompt: str, max_tokens: int = None, temperature: float = None) -> str:
        """
        生成文本

        Args:
            prompt: 提示词
            max_tokens: 最大生成token数
            temperature: 温度参数，控制生成文本的随机性

        Returns:
            生成的文本
        """
        # 构建请求数据
        request_data = {
            "prompt": prompt,
            "max_tokens": max_tokens or DEEPSEEK_MAX_TOKENS,
            "temperature": temperature or DEEPSEEK_TEMPERATURE,
            "provider": self.provider
        }

        # 尝试从缓存获取
        cached_response = self._get_cache(request_data)
        if cached_response:
            return cached_response

        # 根据提供商调用不同的API
        if self.provider == 'deepseek':
            response = self._call_deepseek(prompt, max_tokens, temperature)
        elif self.provider == 'openai':
            response = self._call_openai(prompt, max_tokens, temperature)
        elif self.provider == 'baidu':
            response = self._call_baidu(prompt, max_tokens, temperature)
        else:
            raise ValueError(f"Unsupported AI provider: {self.provider}")

        # 缓存响应
        self._set_cache(request_data, response)

        return response

    def _call_deepseek(self, prompt: str, max_tokens: int = None, temperature: float = None) -> str:
        """调用DeepSeek API"""
        try:
            url = f"{DEEPSEEK_API_BASE}/chat/completions"

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
            }

            # 根据DeepSeek API文档构建请求
            payload = {
                "model": DEEPSEEK_MODEL,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant specialized in travel planning and content generation."},
                    {"role": "user", "content": prompt}
                ],
                "max_tokens": max_tokens or DEEPSEEK_MAX_TOKENS,
                "temperature": temperature or DEEPSEEK_TEMPERATURE,
                "stream": False
            }

            # 发送请求
            response = requests.post(url, headers=headers, json=payload)

            if response.status_code == 200:
                result = response.json()
                content = result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
                return content
            else:
                # 尝试解析错误响应
                try:
                    error_json = response.json()
                    # 直接返回错误JSON，让调用者处理
                    return json.dumps({"error": error_json})
                except:
                    error_message = f"DeepSeek API错误: {response.status_code} - {response.text}"
                    return json.dumps({"error": {"message": error_message}})

        except Exception as e:
            return json.dumps({"error": {"message": f"API调用异常: {str(e)}"}})

    def _call_openai(self, prompt: str, max_tokens: int = None, temperature: float = None) -> str:
        """调用OpenAI API"""
        try:
            # 使用requests直接调用OpenAI API，避免依赖openai库
            url = "https://api.openai.com/v1/chat/completions"

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {OPENAI_API_KEY}"
            }

            payload = {
                "model": OPENAI_MODEL,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant specialized in travel planning and content generation."},
                    {"role": "user", "content": prompt}
                ],
                "max_tokens": max_tokens or OPENAI_MAX_TOKENS,
                "temperature": temperature or OPENAI_TEMPERATURE
            }

            response = requests.post(url, headers=headers, json=payload)

            if response.status_code == 200:
                result = response.json()
                return result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
            else:
                return f"OpenAI API错误: {response.status_code} - {response.text}"

        except Exception as e:
            print(f"OpenAI API error: {str(e)}")
            return f"无法生成内容，请稍后再试。错误: {str(e)}"

    def _call_baidu(self, prompt: str, max_tokens: int = None, temperature: float = None) -> str:
        """调用百度文心一言API"""
        if not self.baidu_access_token:
            self._get_baidu_access_token()
            if not self.baidu_access_token:
                return "无法获取百度API访问令牌，请检查配置。"

        url = f"https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/{BAIDU_MODEL}?access_token={self.baidu_access_token}"

        payload = json.dumps({
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": temperature or OPENAI_TEMPERATURE
        })

        headers = {
            'Content-Type': 'application/json'
        }

        try:
            response = requests.post(url, headers=headers, data=payload)
            if response.status_code == 200:
                result = response.json()
                return result.get("result", "")
            else:
                return f"百度API错误: {response.status_code} - {response.text}"
        except Exception as e:
            print(f"Baidu API error: {str(e)}")
            return f"无法生成内容，请稍后再试。错误: {str(e)}"
