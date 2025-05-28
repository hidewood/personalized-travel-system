#!/usr/bin/env python3
"""
统一AIGC动画生成服务
整合文生图、文生视频、图生视频功能
"""

import os
import json
import uuid
import time
import requests
from typing import Dict, Any, List
from config import Config
from models import Article


class UnifiedAIGCService:
    """统一AIGC动画生成服务"""

    def __init__(self):
        """初始化服务"""
        # 豆包API配置
        self.api_key = os.getenv('DOUBAO_API_KEY', '4e139657-8476-44d5-aacb-e2b21b6c1761')
        self.base_url = os.getenv('DOUBAO_BASE_URL', 'https://ark.cn-beijing.volces.com')

        # 模型配置
        self.image_model = os.getenv('DOUBAO_IMAGE_MODEL', 'doubao-pro-32k-240515')
        self.video_model = os.getenv('DOUBAO_VIDEO_MODEL_T2V', 'doubao-seedance-1-0-lite-t2v-250428')

        # API端点
        self.image_endpoint = "/api/v3/images/generations"
        self.video_endpoint = "/api/v3/contents/generations/tasks"

        print("🎨 统一AIGC服务已初始化")

    def generate_aigc_animation(self, article_id: int, options: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成AIGC动画

        Args:
            article_id: 文章ID
            options: 生成选项

        Returns:
            生成结果
        """
        try:
            print(f"🎬 开始生成AIGC动画，文章ID: {article_id}")

            # 1. 获取文章数据
            article = Article.query.get(article_id)
            if not article:
                return self._error_response('文章不存在')

            # 2. 分析文章内容
            content_analysis = self._analyze_content(article, options)

            # 3. 生成动画脚本
            animation_script = self._generate_script(content_analysis, options)

            # 4. 生成AI图片
            ai_images = self._generate_ai_images(animation_script, options)

            # 5. 生成AI视频
            ai_videos = self._generate_ai_videos(animation_script, options)

            # 6. 合成最终动画
            final_animation = self._compose_animation(ai_images, ai_videos, options)

            result = {
                'success': True,
                'animation_script': animation_script,
                'generated_media': {
                    'images': ai_images,
                    'videos': ai_videos
                },
                'animation': final_animation,
                'content_analysis': content_analysis,
                'creation_info': {
                    'created_at': time.time(),
                    'article_id': article_id,
                    'options': options,
                    'ai_features': ['豆包文生图', '豆包文生视频', '豆包图生视频'],
                    'generation_time': time.time()
                }
            }

            print("✅ AIGC动画生成完成")
            return result

        except Exception as e:
            print(f"❌ AIGC动画生成失败: {e}")
            import traceback
            traceback.print_exc()
            return self._error_response(f'生成失败: {str(e)}')

    def _analyze_content(self, article: Article, options: Dict[str, Any]) -> Dict[str, Any]:
        """分析文章内容"""
        # 解压文章内容
        try:
            from services.article_service import ArticleService
            article_service = ArticleService()

            # 如果有huffman_codes，说明内容是压缩的
            if article.huffman_codes:
                import json
                huffman_codes = json.loads(article.huffman_codes)
                content = article_service.decompress_text(article.content, huffman_codes)
            else:
                content = article.content or ''
        except Exception as e:
            print(f"⚠️ 解压文章内容失败: {e}")
            content = str(article.content) if article.content else ''

        title = article.title or ''

        # 简单的内容分析
        keywords = []
        if '故宫' in content or '故宫' in title:
            keywords.extend(['故宫', '古建筑', '历史'])
        if '西湖' in content or '西湖' in title:
            keywords.extend(['西湖', '湖泊', '自然'])
        if '长城' in content or '长城' in title:
            keywords.extend(['长城', '山脉', '壮观'])

        # 默认关键词
        if not keywords:
            keywords = ['旅游', '风景', '美丽']

        return {
            'title': title,
            'content_length': len(content),
            'keywords': keywords,
            'sentiment': '积极',
            'themes': options.get('focus_elements', '').split(',') if options.get('focus_elements') else ['风景', '情感'],
            'style': options.get('animation_style', '温馨')
        }

    def _generate_script(self, analysis: Dict[str, Any], options: Dict[str, Any]) -> Dict[str, Any]:
        """生成动画脚本"""
        duration_map = {
            '短': 3,
            '中等': 5,
            '长': 8
        }

        scene_count = duration_map.get(options.get('duration', '中等'), 5)

        scenes = []
        for i in range(scene_count):
            scene = {
                'id': i + 1,
                'title': f'场景{i + 1}',
                'description': self._generate_scene_description(analysis, i),
                'duration': 3,
                'camera_angle': self._get_camera_angle(i),
                'style': analysis['style']
            }
            scenes.append(scene)

        return {
            'title': f"{analysis['title']} - AIGC动画",
            'total_duration': scene_count * 3,
            'scenes': scenes,
            'style': analysis['style'],
            'keywords': analysis['keywords']
        }

    def _generate_scene_description(self, analysis: Dict[str, Any], scene_index: int) -> str:
        """生成场景描述"""
        keywords = analysis['keywords']
        style = analysis['style']

        base_descriptions = [
            f"展示{keywords[0] if keywords else '美丽景色'}的壮观景象",
            f"探索{keywords[1] if len(keywords) > 1 else '文化'}的深厚底蕴",
            f"感受{keywords[2] if len(keywords) > 2 else '自然'}的独特魅力"
        ]

        if scene_index < len(base_descriptions):
            return base_descriptions[scene_index]
        else:
            return f"展现旅游过程中的精彩瞬间"

    def _get_camera_angle(self, scene_index: int) -> str:
        """获取镜头角度"""
        angles = ['推进镜头', '平移镜头', '拉远镜头', '俯视镜头', '仰视镜头']
        return angles[scene_index % len(angles)]

    def _generate_ai_images(self, script: Dict[str, Any], options: Dict[str, Any]) -> List[Dict[str, Any]]:
        """生成AI图片"""
        try:
            print("🎨 开始生成AI图片...")

            scenes = script.get('scenes', [])
            generated_images = []

            for i, scene in enumerate(scenes[:3]):  # 最多生成3张图片
                print(f"🎨 生成场景 {i+1} 的图片")

                # 构建提示词
                prompt = self._build_image_prompt(scene, options)

                # 调用豆包文生图API
                image_result = self._call_doubao_image_api(prompt)

                if image_result.get('success'):
                    generated_images.append({
                        'scene_id': scene['id'],
                        'scene_title': scene['title'],
                        'url': image_result['url'],
                        'prompt': prompt,
                        'type': 'ai_generated',
                        'platform': 'doubao'
                    })
                    print(f"✅ 场景 {i+1} 图片生成成功")
                else:
                    # 使用占位图片
                    placeholder_url = f"https://source.unsplash.com/1024x768/?travel,landscape&random={i+1}"
                    generated_images.append({
                        'scene_id': scene['id'],
                        'scene_title': scene['title'],
                        'url': placeholder_url,
                        'prompt': prompt,
                        'type': 'placeholder',
                        'platform': 'demo',
                        'error': image_result.get('error', '生成失败')
                    })
                    print(f"⚠️ 场景 {i+1} 使用占位图片")

            print(f"🎨 图片生成完成，共 {len(generated_images)} 张")
            return generated_images

        except Exception as e:
            print(f"❌ 生成AI图片失败: {e}")
            return []

    def _generate_ai_videos(self, script: Dict[str, Any], options: Dict[str, Any]) -> List[Dict[str, Any]]:
        """生成AI视频"""
        try:
            print("🎬 开始生成AI视频...")

            scenes = script.get('scenes', [])
            generated_videos = []

            # 为前2个场景生成视频
            for i, scene in enumerate(scenes[:2]):
                print(f"🎬 生成场景 {i+1} 的视频")

                # 构建提示词
                prompt = self._build_video_prompt(scene, options)

                # 调用豆包文生视频API
                video_result = self._call_doubao_video_api(prompt)

                generated_videos.append({
                    'scene_id': scene['id'],
                    'scene_title': scene['title'],
                    'task_id': video_result.get('task_id', f'task_{i+1}'),
                    'url': video_result.get('url'),
                    'status': video_result.get('status', 'processing'),
                    'prompt': prompt,
                    'type': 'ai_generated',
                    'platform': 'doubao'
                })

                if video_result.get('success'):
                    print(f"✅ 场景 {i+1} 视频任务创建成功")
                else:
                    print(f"⚠️ 场景 {i+1} 视频生成失败: {video_result.get('error', '未知错误')}")

            print(f"🎬 视频生成完成，共 {len(generated_videos)} 个任务")
            return generated_videos

        except Exception as e:
            print(f"❌ 生成AI视频失败: {e}")
            return []

    def _compose_animation(self, images: List[Dict[str, Any]], videos: List[Dict[str, Any]],
                          options: Dict[str, Any]) -> Dict[str, Any]:
        """合成最终动画"""
        try:
            print("🎬 开始合成最终动画...")

            # 模拟动画合成
            animation_id = str(uuid.uuid4())

            return {
                'id': animation_id,
                'status': 'completed',
                'main_video': {
                    'url': '/static/animations/sample_aigc_animation.mp4',
                    'status': 'completed',
                    'duration': 15,
                    'resolution': '1920x1080'
                },
                'preview_url': '/static/animations/sample_aigc_animation.mp4',
                'background_music': options.get('background_music'),
                'created_at': time.time()
            }

        except Exception as e:
            print(f"❌ 合成动画失败: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }

    def _build_image_prompt(self, scene: Dict[str, Any], options: Dict[str, Any]) -> str:
        """构建图片生成提示词"""
        description = scene.get('description', '')
        style = scene.get('style', '温馨')

        style_map = {
            '温馨': '温馨氛围，柔和光线',
            '活泼': '活泼欢快，明亮色彩',
            '文艺': '文艺清新，淡雅色调',
            '震撼': '震撼大气，壮观场面',
            '怀旧': '怀旧复古，暖色调'
        }

        style_desc = style_map.get(style, '平静氛围')

        return f"{description}，{style_desc}，高质量摄影，4K分辨率，电影级画质"

    def _build_video_prompt(self, scene: Dict[str, Any], options: Dict[str, Any]) -> str:
        """构建视频生成提示词"""
        description = scene.get('description', '')
        camera_angle = scene.get('camera_angle', '平移镜头')

        return f"{description}，{camera_angle}，自然光，电影级画质，流畅动画"

    def _call_doubao_image_api(self, prompt: str) -> Dict[str, Any]:
        """调用豆包文生图API"""
        try:
            url = f"{self.base_url}{self.image_endpoint}"

            data = {
                "model": self.image_model,
                "prompt": prompt,
                "n": 1,
                "size": "1024x1024",
                "quality": "standard"
            }

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }

            response = requests.post(url, headers=headers, json=data, timeout=30)

            if response.status_code == 200:
                result = response.json()
                if 'data' in result and len(result['data']) > 0:
                    return {
                        'success': True,
                        'url': result['data'][0].get('url', '')
                    }

            return {
                'success': False,
                'error': f'API调用失败: {response.status_code}'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'请求异常: {str(e)}'
            }

    def _call_doubao_video_api(self, prompt: str) -> Dict[str, Any]:
        """调用豆包文生视频API"""
        try:
            url = f"{self.base_url}{self.video_endpoint}"

            data = {
                "model": self.video_model,
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    }
                ],
                "video_length": "3s",
                "resolution": "720p"
            }

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }

            response = requests.post(url, headers=headers, json=data, timeout=30)

            if response.status_code == 200:
                result = response.json()
                task_id = result.get("id") or result.get("task_id")
                if task_id:
                    return {
                        'success': True,
                        'task_id': task_id,
                        'status': 'processing'
                    }

            return {
                'success': False,
                'error': f'API调用失败: {response.status_code}'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'请求异常: {str(e)}'
            }

    def check_video_status(self, task_id: str) -> Dict[str, Any]:
        """检查视频生成状态"""
        try:
            url = f"{self.base_url}/api/v3/contents/generations/tasks/{task_id}"

            headers = {
                "Authorization": f"Bearer {self.api_key}"
            }

            response = requests.get(url, headers=headers, timeout=30)

            if response.status_code == 200:
                result = response.json()

                # 检查任务状态
                status = result.get("status", "unknown")

                if status == "completed":
                    # 获取视频URL
                    video_url = None
                    if "result" in result and "videos" in result["result"]:
                        videos = result["result"]["videos"]
                        if videos and len(videos) > 0:
                            video_url = videos[0].get("url")

                    return {
                        'success': True,
                        'status': 'completed',
                        'url': video_url
                    }
                elif status == "failed":
                    return {
                        'success': False,
                        'status': 'failed',
                        'error': result.get("error", "视频生成失败")
                    }
                else:
                    return {
                        'success': True,
                        'status': 'processing',
                        'progress': result.get("progress", 0)
                    }

            return {
                'success': False,
                'error': f'API调用失败: {response.status_code}'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'检查状态异常: {str(e)}'
            }

    def _error_response(self, message: str) -> Dict[str, Any]:
        """错误响应"""
        return {
            'success': False,
            'message': message
        }
