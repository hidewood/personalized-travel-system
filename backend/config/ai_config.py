"""
AI服务配置
包含AI服务的API密钥和配置参数
"""
import os

# DeepSeek配置
DEEPSEEK_API_KEY = 'sk-a75b0124319e4921897613653a69c91a'  # 您提供的API密钥
DEEPSEEK_MODEL = 'deepseek-chat'  # DeepSeek的模型名称
DEEPSEEK_API_BASE = 'https://api.deepseek.com/v1'  # DeepSeek API基础URL
DEEPSEEK_TEMPERATURE = 0.7
DEEPSEEK_MAX_TOKENS = 1000

# OpenAI配置（保留但不使用）
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-3.5-turbo')
OPENAI_TEMPERATURE = float(os.environ.get('OPENAI_TEMPERATURE', '0.7'))
OPENAI_MAX_TOKENS = int(os.environ.get('OPENAI_MAX_TOKENS', '1000'))

# 百度文心一言配置（保留但不使用）
BAIDU_API_KEY = os.environ.get('BAIDU_API_KEY', '')
BAIDU_SECRET_KEY = os.environ.get('BAIDU_SECRET_KEY', '')
BAIDU_MODEL = os.environ.get('BAIDU_MODEL', 'ERNIE-Bot-4')

# 通用配置
DEFAULT_PROVIDER = 'deepseek'  # 默认使用DeepSeek
ENABLE_CACHE = os.environ.get('ENABLE_AI_CACHE', 'True').lower() == 'true'
CACHE_EXPIRATION = int(os.environ.get('AI_CACHE_EXPIRATION', '3600'))  # 缓存过期时间（秒）

# 功能特定配置
SUMMARY_MAX_LENGTH = int(os.environ.get('SUMMARY_MAX_LENGTH', '200'))
PLAN_DETAIL_LEVEL = os.environ.get('PLAN_DETAIL_LEVEL', 'medium')  # 'simple', 'medium', 'detailed'
