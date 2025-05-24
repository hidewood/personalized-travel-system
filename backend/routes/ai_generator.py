# AI生成接口
import time
import json
from flask import Blueprint, request, jsonify, current_app
import os
from utils.response import success, error
from models.location import Location
from models.article import Article
# from services.diary_animation_service import DiaryAnimationService  # 需要安装cv2等库
from services.simple_diary_animation_service import SimpleDiaryAnimationService

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/generate', methods=['POST'])
def generate_animation():
    try:
        # 文件验证
        if 'images' not in request.files:
            return jsonify({"error": "No images uploaded"}), 400

        # 创建保存目录
        os.makedirs('generated', exist_ok=True)

        # 获取提示词
        prompt = request.form.get('prompt', 'A scenic travel animation')

        # 生成唯一文件名
        timestamp = int(time.time())
        filename = f"animation_{timestamp}.txt"
        output_path = os.path.join('generated', filename)

        try:
            # 调用AI服务生成内容描述
            from services.ai_service import AIService
            ai_service = AIService()

            description_prompt = f"""
            请为以下旅游场景生成一段详细的描述，可以用于生成图像或动画：

            场景: {prompt}

            请提供详细的视觉描述，包括场景、颜色、光线、氛围等元素。
            """

            # 调用AI生成
            ai_response = ai_service.generate_text(description_prompt, max_tokens=500)

            # 检查是否包含错误信息
            try:
                error_json = json.loads(ai_response)
                if "error" in error_json:
                    # 如果是API错误，使用本地生成方案
                    print(f"AI服务返回错误: {error_json['error']}")
                    raise Exception("API error")
            except json.JSONDecodeError:
                # 不是JSON，说明是正常的文本响应
                pass

            # 创建一个包含AI生成内容的文件
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"AI Generated Content\n")
                f.write(f"===================\n\n")
                f.write(f"Timestamp: {timestamp}\n")
                f.write(f"Prompt: {prompt}\n\n")
                f.write(f"AI Generated Description:\n")
                f.write(f"{ai_response}\n\n")
                f.write(f"Note: This description would be used to generate an actual image or animation.")

            return jsonify({
                "status": "generated",
                "description": ai_response,
                "url": f"/generated/{filename}"
            }), 200

        except Exception as e:
            # 如果AI服务调用失败，回退到本地生成方案
            print(f"AI服务调用失败，使用本地生成方案: {str(e)}")

            # 使用本地生成方案生成场景描述
            scene_description = generate_scene_description(prompt)

            # 创建一个包含生成内容的文件
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"Generated Content (Fallback)\n")
                f.write(f"===================\n\n")
                f.write(f"Timestamp: {timestamp}\n")
                f.write(f"Prompt: {prompt}\n\n")
                f.write(f"Generated Description:\n")
                f.write(f"{scene_description}\n\n")
                f.write(f"Note: This description would be used to generate an actual image or animation.")

            return jsonify({
                "status": "generated_fallback",
                "description": scene_description,
                "url": f"/generated/{filename}",
                "note": "Generated using fallback method due to AI service error"
            }), 200

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@ai_bp.route('/generate_plan', methods=['POST'])
def generate_travel_plan():
    """
    生成旅行计划
    根据提供的地点和天数生成旅行计划
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        locations = data.get('locations', [])
        days = data.get('days', 1)
        preferences = data.get('preferences', '')

        if not locations:
            return error('No locations provided')

        if not isinstance(locations, list):
            return error('Locations must be a list')

        if not isinstance(days, int) or days < 1:
            return error('Days must be a positive integer')

        # 获取地点信息
        location_objects = []
        for location_id in locations:
            location = Location.query.get(location_id)
            if location:
                location_objects.append(location)

        if not location_objects:
            return error('No valid locations found')

        # 调用AI服务生成旅行计划
        from services.ai_service import AIService

        # 准备地点信息
        location_info = []
        for loc in location_objects:
            loc_type = "未知"
            if loc.type == 0:
                loc_type = "教育"
            elif loc.type == 1:
                loc_type = "文化"
            elif loc.type == 2:
                loc_type = "自然"
            elif loc.type == 3:
                loc_type = "娱乐"

            location_info.append({
                "id": loc.location_id,
                "name": loc.name,
                "type": loc_type,
                "keywords": loc.keyword if loc.keyword else ""
            })

        # 构建提示词
        prompt = f"""
        请为一个{days}天的旅行生成详细的旅行计划。旅行将包括以下地点：

        {json.dumps(location_info, ensure_ascii=False, indent=2)}

        用户偏好: {preferences}

        请根据地点类型和特点，合理安排每天的行程，包括：
        1. 每天游览的地点（平均分配所有地点，最后一天可以安排剩余地点）
        2. 每个地点的游览时间（上午、下午或晚上）
        3. 每个地点的详细游览建议和活动推荐
        4. 考虑地点之间的合理顺序

        请以JSON格式返回，格式如下：
        {{
            "title": "旅行计划标题",
            "days": [
                {{
                    "day": 1,
                    "locations": [
                        {{
                            "location_id": 地点ID,
                            "name": "地点名称",
                            "description": "详细的游览建议",
                            "time": "游览时间段"
                        }}
                    ]
                }}
            ]
        }}

        只返回JSON格式，不要有其他说明文字。
        """

        # 根据详细程度调整提示词
        plan_detail_level = current_app.config.get('PLAN_DETAIL_LEVEL', 'medium')
        if plan_detail_level == 'detailed':
            prompt += "\n请提供非常详细的游览建议，包括景点特色、历史背景、推荐活动等。"
        elif plan_detail_level == 'simple':
            prompt += "\n请提供简洁的游览建议，重点突出必看景点和活动。"

        try:
            # 调用AI生成
            ai_service = AIService()
            ai_response = ai_service.generate_text(prompt, max_tokens=2000)

            try:
                # 尝试解析JSON响应
                plan = json.loads(ai_response)

                # 检查是否包含错误信息
                if "error" in plan:
                    # 如果是API错误，使用本地生成方案
                    print(f"AI服务返回错误: {plan['error']}")
                    return generate_fallback_plan(location_objects, days, preferences)

                return success({'plan': plan}, 'Travel plan generated successfully')
            except json.JSONDecodeError:
                # 如果AI返回的不是有效JSON，尝试提取JSON部分
                import re
                json_match = re.search(r'({[\s\S]*})', ai_response)
                if json_match:
                    try:
                        json_str = json_match.group(1)
                        plan = json.loads(json_str)
                        return success({'plan': plan}, 'Travel plan generated successfully')
                    except:
                        pass

                # 如果仍然无法解析，回退到传统方法
                return generate_fallback_plan(location_objects, days, preferences)
        except Exception as e:
            # 如果AI服务调用失败，回退到传统方法
            print(f"AI服务调用失败: {str(e)}")
            return generate_fallback_plan(location_objects, days, preferences)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating travel plan: {str(e)}')

def generate_fallback_plan(location_objects, days, preferences=None):
    """
    使用传统方法生成旅行计划（作为AI服务失败时的回退方案）

    Args:
        location_objects: 地点对象列表
        days: 旅行天数
        preferences: 用户偏好，如"文化"、"自然"等
    """
    # 生成旅行计划标题
    title = f'旅行计划 ({days}天)'
    if preferences:
        title = f'{preferences}主题{title}'

    # 生成旅行计划
    plan = {
        'title': title,
        'days': []
    }

    # 每天安排地点
    locations_per_day = max(1, len(location_objects) // days)
    for day in range(1, days + 1):
        day_plan = {
            'day': day,
            'locations': []
        }

        # 获取当天的地点
        start_idx = (day - 1) * locations_per_day
        end_idx = min(start_idx + locations_per_day, len(location_objects))

        # 如果是最后一天，把剩余的地点都安排上
        if day == days:
            end_idx = len(location_objects)

        for i in range(start_idx, end_idx):
            location = location_objects[i]

            # 根据地点类型和用户偏好生成不同的描述
            description = '参观这个地点，了解当地文化。'

            # 根据地点类型生成基础描述
            if location.type == 0:  # 教育类
                base_desc = f'参观{location.name}，感受学术氛围'
                if preferences == '文化':
                    description = f'{base_desc}，了解其深厚的文化底蕴和历史意义。建议参观主要展馆和历史建筑，聆听讲解员的详细介绍。'
                else:
                    description = f'{base_desc}。这里有丰富的教育资源和学术氛围，值得细细品味。'

            elif location.type == 1:  # 文化类
                base_desc = f'参观{location.name}，了解历史文化'
                if preferences == '文化':
                    description = f'{base_desc}。这里是文化瑰宝，建议您深入了解其历史背景、建筑特色和文化意义，可以请专业导游进行讲解。'
                else:
                    description = f'{base_desc}。这里有丰富的文化遗产和历史故事，值得一游。'

            elif location.type == 2:  # 自然类
                base_desc = f'游览{location.name}，欣赏自然风光'
                if preferences == '文化':
                    description = f'{base_desc}，同时了解这里的人文历史和文化背景。自然景观中往往蕴含着深厚的文化内涵。'
                else:
                    description = f'{base_desc}。这里有壮丽的自然景观，是放松身心的好去处。'

            elif location.type == 3:  # 娱乐类
                base_desc = f'前往{location.name}，享受休闲时光'
                if preferences == '文化':
                    description = f'{base_desc}，体验当地特色文化活动和娱乐方式。了解现代文化与传统文化的融合。'
                else:
                    description = f'{base_desc}。这里有丰富的娱乐设施和活动，适合放松娱乐。'

            # 生成时间安排
            if i == start_idx:
                time_slot = '上午9:00-12:00'
            elif i == end_idx - 1:
                time_slot = '下午16:00-18:00'
            else:
                time_slot = '下午13:00-16:00'

            day_plan['locations'].append({
                'location_id': location.location_id,
                'name': location.name,
                'description': description,
                'time': time_slot
            })

        plan['days'].append(day_plan)

    return success({'plan': plan}, 'Travel plan generated successfully (fallback method)')

@ai_bp.route('/generate_summary', methods=['POST'])
def generate_article_summary():
    """
    生成文章摘要
    根据文章ID生成摘要
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        article_id = data.get('article_id')
        max_length = data.get('max_length', current_app.config.get('SUMMARY_MAX_LENGTH', 200))

        if not article_id:
            return error('No article_id provided')

        # 获取文章
        article = Article.query.get(article_id)

        if not article:
            return error('Article not found')

        # 获取文章内容
        content = article.content

        # 如果文章内容是压缩的，需要解压
        if article.huffman_codes:
            from services.article_service import ArticleService
            import json
            service = ArticleService()
            # 将JSON字符串解析为字典
            huffman_codes = json.loads(article.huffman_codes)
            content = service.decompress_text(article.content, huffman_codes)

        # 确保content是字符串
        if isinstance(content, bytes):
            content = content.decode('utf-8')

        try:
            # 调用AI服务生成摘要
            from services.ai_service import AIService
            ai_service = AIService()

            # 构建提示词
            prompt = f"""
            请为以下文章生成一个简洁、准确的摘要，长度不超过{max_length}个字符：

            标题: {article.title}

            内容:
            {content[:3000]}  # 限制输入长度，避免超出AI模型的上下文限制

            请确保摘要包含文章的主要观点和关键信息。
            """

            # 调用AI生成
            ai_response = ai_service.generate_text(prompt, max_tokens=max_length // 2)  # 估算token数约为字符数的一半

            # 检查是否包含错误信息
            try:
                error_json = json.loads(ai_response)
                if "error" in error_json:
                    # 如果是API错误，使用本地生成方案
                    print(f"AI服务返回错误: {error_json['error']}")
                    raise Exception("API error")
            except json.JSONDecodeError:
                # 不是JSON，说明是正常的文本响应
                pass

            # 确保摘要不超过最大长度
            if len(ai_response) > max_length:
                ai_response = ai_response[:max_length-3] + '...'

            return success({'summary': ai_response}, 'Article summary generated successfully')

        except Exception as e:
            # 如果AI服务调用失败，回退到简单摘要生成
            print(f"AI服务调用失败，使用本地生成方案: {str(e)}")

            # 提取文章的前几句话作为摘要
            sentences = content.split('。')[:3]
            simple_summary = '。'.join(sentences)

            # 确保摘要不超过最大长度
            if len(simple_summary) > max_length:
                simple_summary = simple_summary[:max_length-3] + '...'

            return success({
                'summary': simple_summary,
                'note': 'Generated using fallback method due to AI service error'
            }, 'Article summary generated successfully (fallback method)')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating article summary: {str(e)}')

@ai_bp.route('/generate_description', methods=['POST'])
def generate_location_description():
    """
    生成地点描述
    根据地点ID生成详细的地点描述
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        location_id = data.get('location_id')
        style = data.get('style', '详细')  # 详细、简洁、文学
        focus = data.get('focus', '综合')  # 历史、文化、建筑、自然等

        if not location_id:
            return error('No location_id provided')

        # 获取地点
        location = Location.query.get(location_id)

        if not location:
            return error('Location not found')

        # 获取地点类型
        location_type = "未知"
        if location.type == 0:
            location_type = "教育"
        elif location.type == 1:
            location_type = "文化"
        elif location.type == 2:
            location_type = "自然"
        elif location.type == 3:
            location_type = "娱乐"

        try:
            # 调用AI服务生成地点描述
            from services.ai_service import AIService
            ai_service = AIService()

            # 构建提示词
            prompt = f"""
            请为以下旅游地点生成一段{style}的描述，重点关注{focus}方面：

            地点名称: {location.name}
            地点类型: {location_type}
            关键词: {location.keyword if location.keyword else "无"}

            描述应该包括地点的特色、历史背景、文化意义、建筑特点、自然风光等方面，让游客对这个地点有全面的了解。
            """

            # 根据风格调整提示词
            if style == '详细':
                prompt += "\n请提供全面、详尽的描述，包括各个方面的信息。"
            elif style == '简洁':
                prompt += "\n请提供简洁明了的描述，突出最重要的特点。"
            elif style == '文学':
                prompt += "\n请使用优美的文学语言，生动形象地描述这个地点，营造吸引人的氛围。"

            # 根据重点调整提示词
            if focus == '历史':
                prompt += "\n请重点描述这个地点的历史背景、历史事件和历史意义。"
            elif focus == '文化':
                prompt += "\n请重点描述这个地点的文化特色、文化活动和文化意义。"
            elif focus == '建筑':
                prompt += "\n请重点描述这个地点的建筑风格、建筑特点和建筑历史。"
            elif focus == '自然':
                prompt += "\n请重点描述这个地点的自然风光、自然景观和生态环境。"

            # 调用AI生成
            ai_response = ai_service.generate_text(prompt, max_tokens=1000)

            # 检查是否包含错误信息
            try:
                error_json = json.loads(ai_response)
                if "error" in error_json:
                    # 如果是API错误，使用本地生成方案
                    print(f"AI服务返回错误: {error_json['error']}")
                    raise Exception("API error")
            except json.JSONDecodeError:
                # 不是JSON，说明是正常的文本响应
                pass

            return success({
                'description': ai_response,
                'style': style,
                'focus': focus
            }, 'Location description generated successfully')

        except Exception as e:
            # 如果AI服务调用失败，回退到本地生成方案
            print(f"AI服务调用失败，使用本地生成方案: {str(e)}")

            # 生成本地描述
            description = generate_local_description(location, location_type, style, focus)

            return success({
                'description': description,
                'style': style,
                'focus': focus,
                'note': 'Generated using fallback method due to AI service error'
            }, 'Location description generated successfully (fallback method)')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating location description: {str(e)}')

@ai_bp.route('/generate_tips', methods=['POST'])
def generate_travel_tips():
    """
    生成旅游建议
    根据用户偏好和目的地生成旅游建议
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        location_ids = data.get('location_ids', [])
        season = data.get('season', '四季')  # 春季、夏季、秋季、冬季、四季
        preferences = data.get('preferences', [])  # 美食、文化、自然等
        budget = data.get('budget', '中等')  # 经济、中等、豪华

        if not location_ids:
            return error('No location_ids provided')

        if not isinstance(location_ids, list):
            return error('location_ids must be a list')

        # 获取地点
        locations = []
        for location_id in location_ids:
            location = Location.query.get(location_id)
            if location:
                locations.append(location)

        if not locations:
            return error('No valid locations found')

        try:
            # 调用AI服务生成旅游建议
            from services.ai_service import AIService
            ai_service = AIService()

            # 准备地点信息
            location_info = []
            for loc in locations:
                loc_type = "未知"
                if loc.type == 0:
                    loc_type = "教育"
                elif loc.type == 1:
                    loc_type = "文化"
                elif loc.type == 2:
                    loc_type = "自然"
                elif loc.type == 3:
                    loc_type = "娱乐"

                location_info.append({
                    "id": loc.location_id,
                    "name": loc.name,
                    "type": loc_type,
                    "keywords": loc.keyword if loc.keyword else ""
                })

            # 构建提示词
            prompt = f"""
            请为以下旅游地点生成详细的旅游建议：

            地点信息：
            {json.dumps(location_info, ensure_ascii=False, indent=2)}

            季节：{season}
            用户偏好：{', '.join(preferences) if preferences else '无特定偏好'}
            预算：{budget}

            请提供以下几个方面的建议：
            1. 季节性建议：根据所选季节提供的特定建议，如穿着、活动等
            2. 行程安排建议：如何合理安排这些地点的游览顺序和时间
            3. 交通建议：如何在这些地点之间移动，推荐的交通方式
            4. 美食建议：推荐的当地特色美食和餐厅
            5. 预算建议：根据用户预算提供的消费建议

            请以JSON格式返回，格式如下：
            {{
                "seasonal_tips": ["季节性建议1", "季节性建议2", ...],
                "itinerary_tips": ["行程安排建议1", "行程安排建议2", ...],
                "transportation_tips": ["交通建议1", "交通建议2", ...],
                "food_tips": ["美食建议1", "美食建议2", ...],
                "budget_tips": ["预算建议1", "预算建议2", ...]
            }}

            只返回JSON格式，不要有其他说明文字。
            """

            # 调用AI生成
            ai_response = ai_service.generate_text(prompt, max_tokens=1500)

            try:
                # 尝试解析JSON响应
                tips = json.loads(ai_response)

                # 检查是否包含错误信息
                if "error" in tips:
                    # 如果是API错误，使用本地生成方案
                    print(f"AI服务返回错误: {tips['error']}")
                    raise Exception("API error")

                return success({'tips': tips}, 'Travel tips generated successfully')
            except json.JSONDecodeError:
                # 如果AI返回的不是有效JSON，尝试提取JSON部分
                import re
                json_match = re.search(r'({[\s\S]*})', ai_response)
                if json_match:
                    try:
                        json_str = json_match.group(1)
                        tips = json.loads(json_str)
                        return success({'tips': tips}, 'Travel tips generated successfully')
                    except:
                        pass

                # 如果仍然无法解析，回退到传统方法
                print("AI返回的不是有效JSON，回退到传统方法")
                return generate_fallback_tips(locations, season, preferences, budget)

        except Exception as e:
            # 如果AI服务调用失败，回退到传统方法
            print(f"AI服务调用失败，使用本地生成方案: {str(e)}")
            return generate_fallback_tips(locations, season, preferences, budget)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating travel tips: {str(e)}')

@ai_bp.route('/generate_diary_animation', methods=['POST'])
def generate_diary_animation():
    """
    基于日记内容生成旅游动画
    利用用户的旅游日记中的图片、视频、文本内容生成个性化动画
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        article_id = data.get('article_id')
        style = data.get('style', 'cinematic')  # cinematic, slideshow, storytelling

        if not article_id:
            return error('No article_id provided')

        # 验证文章是否存在
        article = Article.query.get(article_id)
        if not article:
            return error('Article not found')

        # 验证动画风格
        valid_styles = ['cinematic', 'slideshow', 'storytelling']
        if style not in valid_styles:
            return error(f'Invalid style. Valid styles: {", ".join(valid_styles)}')

        try:
            # 使用简化版动画生成服务（完整版需要安装cv2等库）
            simple_service = SimpleDiaryAnimationService()
            animation_config = simple_service.generate_diary_animation_config(article_id, style)

            if animation_config:
                return success({
                    'animation_config': animation_config,
                    'preview_url': animation_config.get('preview_url'),
                    'article_id': article_id,
                    'style': style,
                    'message': 'Diary animation config generated successfully',
                    'note': 'This generates animation configuration. For actual video file, install video processing libraries.'
                }, 'Diary animation config generated successfully')
            else:
                return error('Failed to generate diary animation config')

        except Exception as e:
            print(f"Diary animation generation failed: {str(e)}")
            # 回退到简单的动画描述生成
            return generate_fallback_diary_animation(article, style)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating diary animation: {str(e)}')

@ai_bp.route('/generate_diary_storyboard', methods=['POST'])
def generate_diary_storyboard():
    """
    基于日记内容生成动画故事板
    为用户提供动画预览和编辑建议
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        article_id = data.get('article_id')
        style = data.get('style', 'cinematic')

        if not article_id:
            return error('No article_id provided')

        # 验证文章是否存在
        article = Article.query.get(article_id)
        if not article:
            return error('Article not found')

        try:
            # 使用简化版动画生成服务生成故事板
            simple_service = SimpleDiaryAnimationService()

            # 提取文章内容
            content_data = simple_service._extract_article_content(article)
            if not content_data:
                return error('Failed to extract article content')

            # 生成动画脚本
            animation_script = simple_service._generate_animation_script(content_data, style)

            return success({
                'storyboard': animation_script,
                'content_summary': {
                    'title': content_data['title'],
                    'location': content_data['location'],
                    'images_count': len(content_data['images']),
                    'videos_count': len(content_data['videos']),
                    'content_length': len(content_data['content'])
                },
                'article_id': article_id,
                'style': style
            }, 'Diary storyboard generated successfully')

        except Exception as e:
            print(f"Storyboard generation failed: {str(e)}")
            return error(f'Failed to generate storyboard: {str(e)}')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating diary storyboard: {str(e)}')

def generate_fallback_diary_animation(article: Article, style: str):
    """
    生成回退的日记动画描述（当真正的动画生成失败时）
    """
    try:
        # 解压文章内容
        content = article.content
        if article.huffman_codes:
            from services.article_service import ArticleService
            service = ArticleService()
            huffman_codes = json.loads(article.huffman_codes)
            content = service.decompress_text(article.content, huffman_codes)

        if isinstance(content, bytes):
            content = content.decode('utf-8')

        # 收集媒体信息
        images = []
        for i in range(1, 7):
            if i == 1:
                url = article.image_url
            else:
                url = getattr(article, f'image_url_{i}', None)
            if url:
                images.append(url)

        videos = []
        for i in range(1, 4):
            if i == 1:
                url = article.video_url
            else:
                url = getattr(article, f'video_url_{i}', None)
            if url:
                videos.append(url)

        # 生成动画描述
        animation_description = f"""
        基于您的旅游日记《{article.title}》生成的{style}风格动画描述：

        📍 地点：{article.location or '未指定'}
        🖼️ 图片数量：{len(images)}个
        🎥 视频数量：{len(videos)}个
        📝 内容长度：{len(content)}字符

        动画构成：
        1. 开场：标题"{article.title}"淡入效果
        2. 地点介绍：显示地点信息
        3. 图片展示：{len(images)}张图片依次展示，每张4秒
        4. 视频片段：{len(videos)}个视频片段穿插其中
        5. 文字叙述：基于日记内容的关键句子
        6. 结尾：感谢观看的文字

        建议配乐：根据{style}风格选择合适的背景音乐
        总时长：约{(len(images) * 4 + len(videos) * 5 + 10)}秒

        注意：这是动画描述，实际动画生成需要视频处理服务支持。
        """

        return success({
            'animation_description': animation_description,
            'article_id': article.article_id,
            'style': style,
            'media_summary': {
                'images': images,
                'videos': videos,
                'images_count': len(images),
                'videos_count': len(videos)
            },
            'note': 'This is a fallback description. Actual video generation requires additional video processing services.'
        }, 'Diary animation description generated successfully (fallback method)')

    except Exception as e:
        return error(f'Error generating fallback diary animation: {str(e)}')

@ai_bp.route('/generate_simple_diary_animation', methods=['POST'])
def generate_simple_diary_animation():
    """
    生成简化版日记动画配置
    不依赖复杂的视频处理库，生成可在前端播放的动画配置
    """
    try:
        data = request.get_json()

        if not data:
            return error('No data provided')

        article_id = data.get('article_id')
        style = data.get('style', 'cinematic')

        if not article_id:
            return error('No article_id provided')

        # 验证文章是否存在
        article = Article.query.get(article_id)
        if not article:
            return error('Article not found')

        # 验证动画风格
        valid_styles = ['cinematic', 'slideshow', 'storytelling']
        if style not in valid_styles:
            return error(f'Invalid style. Valid styles: {", ".join(valid_styles)}')

        try:
            # 使用简化版动画生成服务
            simple_service = SimpleDiaryAnimationService()
            animation_config = simple_service.generate_diary_animation_config(article_id, style)

            if animation_config:
                return success({
                    'animation_config': animation_config,
                    'preview_available': True,
                    'message': 'Simple diary animation config generated successfully'
                }, 'Simple diary animation config generated successfully')
            else:
                return error('Failed to generate simple diary animation config')

        except Exception as e:
            print(f"Simple diary animation generation failed: {str(e)}")
            return error(f'Failed to generate simple diary animation: {str(e)}')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating simple diary animation: {str(e)}')

@ai_bp.route('/preview_diary_animation', methods=['GET'])
def preview_diary_animation():
    """
    生成日记动画的HTML预览页面
    """
    try:
        article_id = request.args.get('article_id')
        style = request.args.get('style', 'cinematic')

        if not article_id:
            return error('No article_id provided')

        try:
            article_id = int(article_id)
        except ValueError:
            return error('Invalid article_id format')

        # 验证文章是否存在
        article = Article.query.get(article_id)
        if not article:
            return error('Article not found')

        try:
            # 生成HTML预览
            simple_service = SimpleDiaryAnimationService()
            preview_url = simple_service.generate_html_preview(article_id, style)

            if preview_url:
                # 重定向到预览页面
                from flask import redirect
                return redirect(preview_url)
            else:
                return error('Failed to generate preview')

        except Exception as e:
            print(f"Preview generation failed: {str(e)}")
            return error(f'Failed to generate preview: {str(e)}')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error generating preview: {str(e)}')

@ai_bp.route('/diary_animation_info', methods=['GET'])
def get_diary_animation_info():
    """
    获取日记动画生成的相关信息
    """
    try:
        article_id = request.args.get('article_id')

        if not article_id:
            return error('No article_id provided')

        try:
            article_id = int(article_id)
        except ValueError:
            return error('Invalid article_id format')

        # 验证文章是否存在
        article = Article.query.get(article_id)
        if not article:
            return error('Article not found')

        # 分析文章内容
        simple_service = SimpleDiaryAnimationService()
        content_data = simple_service._extract_article_content(article)

        if not content_data:
            return error('Failed to extract article content')

        # 返回分析结果
        return success({
            'article_info': {
                'article_id': article_id,
                'title': content_data['title'],
                'location': content_data['location'],
                'content_length': len(content_data['content']),
                'created_at': content_data['created_at'].isoformat() if content_data['created_at'] else None
            },
            'media_analysis': {
                'images_count': len(content_data['images']),
                'videos_count': len(content_data['videos']),
                'images': content_data['images'],
                'videos': content_data['videos']
            },
            'animation_potential': {
                'can_generate': len(content_data['images']) > 0 or len(content_data['videos']) > 0,
                'estimated_duration': len(content_data['images']) * 4 + len(content_data['videos']) * 6 + 10,
                'recommended_style': 'cinematic' if len(content_data['images']) >= 3 else 'slideshow'
            },
            'available_styles': ['cinematic', 'slideshow', 'storytelling']
        }, 'Diary animation info retrieved successfully')

    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error getting diary animation info: {str(e)}')

def generate_local_description(location, location_type, style, focus):
    """
    使用本地方法生成地点描述

    Args:
        location: 地点对象
        location_type: 地点类型（教育、文化、自然、娱乐）
        style: 描述风格（详细、简洁、文学）
        focus: 描述重点（历史、文化、建筑、自然）

    Returns:
        生成的描述文本
    """
    # 基础描述
    base_description = f"{location.name}是一个{location_type}类型的地点"
    if location.keyword:
        base_description += f"，以{location.keyword}而闻名"
    base_description += "。"

    # 根据地点类型添加特定描述
    type_description = ""
    if location.type == 0:  # 教育类
        type_description = f"{location.name}拥有浓厚的学术氛围，是学习和研究的理想场所。这里有丰富的教育资源和历史积淀，吸引了众多学者和游客前来参观。"
    elif location.type == 1:  # 文化类
        type_description = f"{location.name}是文化瑰宝，蕴含着丰富的历史和文化内涵。这里保存了许多珍贵的文化遗产，展示了当地独特的文化特色。"
    elif location.type == 2:  # 自然类
        type_description = f"{location.name}拥有壮丽的自然风光，四季景色各异。这里的自然环境保存完好，是亲近自然、放松身心的绝佳去处。"
    elif location.type == 3:  # 娱乐类
        type_description = f"{location.name}提供多样化的娱乐活动，适合各个年龄段的游客。这里设施完善，服务周到，能够带给游客愉快的体验。"

    # 根据重点添加特定描述
    focus_description = ""
    if focus == '历史':
        focus_description = f"{location.name}有着悠久的历史，见证了时代的变迁。历史上，这里曾发生过许多重要事件，留下了丰富的历史遗迹和故事。"
    elif focus == '文化':
        focus_description = f"{location.name}是文化交流的重要场所，汇聚了多元的文化元素。这里经常举办各类文化活动，展示当地独特的文化魅力。"
    elif focus == '建筑':
        focus_description = f"{location.name}的建筑风格独特，融合了传统与现代元素。建筑设计精巧，结构合理，是建筑艺术的典范。"
    elif focus == '自然':
        focus_description = f"{location.name}自然环境优美，生态系统丰富多样。这里的自然景观四季变化，每个季节都有不同的美丽风景。"
    else:  # 综合
        focus_description = f"{location.name}是一个综合性的旅游目的地，兼具历史、文化、建筑和自然等多方面的特色。无论您对哪方面感兴趣，都能在这里找到满足。"

    # 根据风格组合最终描述
    if style == '简洁':
        # 简洁风格：基础描述 + 简短的类型描述
        final_description = f"{base_description} {type_description.split('。')[0]}。"
    elif style == '文学':
        # 文学风格：更加优美的语言
        literary_intro = f"漫步于{location.name}，仿佛穿越时空的长廊。"
        literary_body = ""
        if location.type == 0:  # 教育类
            literary_body = f"这里书香氤氲，学术氛围浓厚，是知识的殿堂，智慧的源泉。每一砖每一瓦都诉说着求知的故事，每一草每一木都传递着学术的芬芳。"
        elif location.type == 1:  # 文化类
            literary_body = f"这里文化底蕴深厚，历史长河中沉淀的珍珠在此闪耀。古老的传说与现代的活力在此交融，编织成一幅绚丽的文化画卷。"
        elif location.type == 2:  # 自然类
            literary_body = f"这里自然风光旖旎，四季更迭间展现不同的美丽。清风拂面，鸟语花香，仿佛置身于大自然的诗篇中，让人流连忘返。"
        elif location.type == 3:  # 娱乐类
            literary_body = f"这里欢声笑语不断，是都市喧嚣中的欢乐岛屿。多彩的活动如繁星点点，点亮每位游客的美好时光，留下难忘的记忆。"

        literary_ending = f"无论何时来到{location.name}，都能感受到它独特的魅力，让人心驰神往，流连忘返。"
        final_description = f"{literary_intro} {literary_body} {literary_ending}"
    else:  # 详细
        # 详细风格：包含所有信息
        visit_tips = f"游览{location.name}时，建议预留足够的时间，细细品味其中的特色。最佳游览季节是春秋两季，天气宜人，景色优美。"
        final_description = f"{base_description} {type_description} {focus_description} {visit_tips}"

    return final_description

def generate_scene_description(prompt):
    """
    使用本地方法生成场景描述

    Args:
        prompt: 用户提供的场景提示词

    Returns:
        生成的场景描述文本
    """
    # 提取关键词
    keywords = prompt.lower().split()

    # 场景类型识别
    scene_type = "旅游"
    if any(word in keywords for word in ["城市", "街道", "建筑", "摩天大楼"]):
        scene_type = "城市"
    elif any(word in keywords for word in ["山", "森林", "湖", "海", "河", "自然"]):
        scene_type = "自然"
    elif any(word in keywords for word in ["历史", "古代", "古迹", "遗址", "博物馆"]):
        scene_type = "历史"
    elif any(word in keywords for word in ["海滩", "度假", "休闲", "放松"]):
        scene_type = "度假"

    # 时间设置
    time_of_day = "白天"
    if any(word in keywords for word in ["夜", "晚上", "黄昏", "日落"]):
        time_of_day = "夜晚"
    elif any(word in keywords for word in ["早晨", "日出", "黎明"]):
        time_of_day = "清晨"
    elif any(word in keywords for word in ["下午", "傍晚", "黄昏"]):
        time_of_day = "傍晚"

    # 天气设置
    weather = "晴朗"
    if any(word in keywords for word in ["雨", "雨天", "下雨"]):
        weather = "雨天"
    elif any(word in keywords for word in ["雪", "雪景", "下雪"]):
        weather = "雪天"
    elif any(word in keywords for word in ["雾", "雾气", "薄雾"]):
        weather = "雾天"
    elif any(word in keywords for word in ["云", "多云"]):
        weather = "多云"

    # 根据场景类型生成描述
    if scene_type == "城市":
        if time_of_day == "白天":
            base_desc = f"这是一个充满活力的城市场景，高耸的摩天大楼在蓝天的映衬下显得格外壮观。街道上人来人往，各种现代建筑展示着城市的繁华与现代感。"
        elif time_of_day == "夜晚":
            base_desc = f"夜幕下的城市灯火辉煌，霓虹灯和街灯将整个城市装点得如梦如幻。摩天大楼的轮廓在夜空中勾勒出城市的天际线，反射着五彩斑斓的光芒。"
        else:
            base_desc = f"{time_of_day}的城市沐浴在柔和的光线中，建筑物的轮廓清晰可见，街道上的人们悠闲地漫步，享受着这美好的时刻。"

    elif scene_type == "自然":
        if weather == "晴朗":
            base_desc = f"这是一幅壮丽的自然风光，蓝天白云下，绿树成荫，山峦起伏。清澈的水面反射着周围的景色，形成了一幅和谐的自然画卷。"
        elif weather == "雨天":
            base_desc = f"雨水轻轻地洒落在大自然中，给一切都蒙上了一层朦胧的面纱。雨滴打在叶子上，发出沙沙的声音，空气中弥漫着泥土的芬芳。"
        else:
            base_desc = f"{weather}的自然景观展现出独特的魅力，光线透过云层，在地面上形成斑驳的光影，增添了几分神秘感。"

    elif scene_type == "历史":
        base_desc = f"这是一个充满历史感的场景，古老的建筑和遗迹诉说着过去的故事。石块和雕刻上的纹理展示了时间的痕迹，让人仿佛穿越到了过去的时光。"

    elif scene_type == "度假":
        base_desc = f"这是一个完美的度假胜地，碧海蓝天，金色的沙滩延伸至远方。椰子树随风摇曳，海浪轻轻拍打着岸边，营造出一种放松和宁静的氛围。"

    else:  # 默认旅游场景
        base_desc = f"这是一个迷人的旅游场景，融合了自然美景和人文风情。远处的风景如画，近处的细节生动有趣，是一个值得探索的地方。"

    # 添加特定的提示词元素
    specific_elements = ""
    for word in keywords:
        if word not in ["城市", "自然", "历史", "度假", "白天", "夜晚", "清晨", "傍晚", "晴朗", "雨天", "雪天", "雾天", "多云"]:
            specific_elements += f"场景中可以看到{word}，"

    if specific_elements:
        specific_elements = "在这个场景中，" + specific_elements[:-1] + "。"

    # 组合最终描述
    colors_and_mood = ""
    if time_of_day == "白天":
        colors_and_mood = "场景色彩明亮，充满活力，给人一种积极向上的感觉。"
    elif time_of_day == "夜晚":
        colors_and_mood = "场景色彩深沉，蓝色和紫色调为主，星空点缀其中，营造出神秘而浪漫的氛围。"
    elif time_of_day == "清晨":
        colors_and_mood = "场景沐浴在金色和橙色的晨光中，充满希望和新生的气息，给人一种宁静而温暖的感觉。"
    elif time_of_day == "傍晚":
        colors_and_mood = "场景笼罩在金色和橙红色的夕阳光芒中，色彩温暖而丰富，营造出一种温馨而略带感伤的氛围。"

    final_description = f"{base_desc} {specific_elements} {colors_and_mood} 整个场景构图平衡，视角恰到好处，细节丰富，光影效果自然，是一幅令人心旷神怡的{scene_type}画面。"

    return final_description

def generate_fallback_tips(locations, season, preferences, budget):
    """
    使用传统方法生成旅游建议（作为AI服务失败时的回退方案）

    Args:
        locations: 地点对象列表
        season: 季节，如"春季"、"夏季"等
        preferences: 用户偏好，如"美食"、"文化"等
        budget: 预算，如"经济"、"中等"、"豪华"
    """
    # 生成基本的旅游建议
    location_names = [loc.name for loc in locations]

    # 处理偏好，确保它是列表
    if preferences and not isinstance(preferences, list):
        preferences = [preferences]

    # 季节性建议
    seasonal_tips = []
    if season == '春季':
        seasonal_tips = [
            f"春季游览{', '.join(location_names)}时，天气多变，建议携带轻便外套。",
            "春季是赏花的好时节，可以关注当地的花期信息。",
            "春季雨水较多，建议携带雨具。"
        ]
    elif season == '夏季':
        seasonal_tips = [
            f"夏季游览{', '.join(location_names)}时，天气炎热，建议做好防晒措施。",
            "多补充水分，避免中暑。",
            "可以选择清晨或傍晚时分游览，避开正午高温。"
        ]
    elif season == '秋季':
        seasonal_tips = [
            f"秋季游览{', '.join(location_names)}时，天气凉爽，是旅游的好季节。",
            "早晚温差较大，建议携带外套。",
            "秋季是观赏红叶的好时节，可以关注当地的红叶情况。"
        ]
    elif season == '冬季':
        seasonal_tips = [
            f"冬季游览{', '.join(location_names)}时，天气寒冷，建议穿着保暖衣物。",
            "注意防滑，特别是在雪天。",
            "可以体验当地的冬季特色活动。"
        ]
    else:
        seasonal_tips = [
            f"游览{', '.join(location_names)}时，请关注天气预报，做好相应准备。",
            "不同季节有不同的特色，建议提前了解。",
            "携带适合当季的衣物和装备。"
        ]

    # 行程安排建议
    itinerary_tips = [
        f"建议将{', '.join(location_names)}的游览分散在不同的日期，避免过于疲劳。",
        "每个景点预留足够的游览时间，不要过于赶路。",
        "可以根据地点的位置安排合理的游览顺序，减少往返时间。"
    ]

    # 根据用户偏好添加特定建议
    if preferences:
        if '文化' in preferences:
            itinerary_tips.append("建议优先安排文化类景点，如博物馆、历史遗迹等，并为每个景点预留充足时间深入了解其文化背景。")
            itinerary_tips.append("可以考虑请专业导游讲解，更好地理解当地文化。")
        if '美食' in preferences:
            itinerary_tips.append("建议在行程中穿插当地特色餐厅，体验地道美食。")
            itinerary_tips.append("可以参加美食之旅或烹饪课程，深入了解当地饮食文化。")
        if '自然' in preferences:
            itinerary_tips.append("建议安排足够的时间在自然景点，可以进行徒步、摄影等活动。")
            itinerary_tips.append("自然景点游览时间最好避开正午，选择早晨或傍晚光线更佳的时段。")

    # 交通建议
    transportation_tips = [
        "可以使用公共交通工具，如地铁、公交等，经济环保。",
        "如果地点分散，可以考虑租车或打车。",
        "提前规划路线，避免高峰期出行。"
    ]

    # 美食建议
    food_tips = [
        "尝试当地的特色美食，体验地方文化。",
        "可以通过美食APP查找评价高的餐厅。",
        "注意饮食卫生，避免食物中毒。"
    ]

    # 预算建议
    budget_tips = []
    if budget == '经济':
        budget_tips = [
            "选择经济型住宿，如青年旅舍或经济型酒店。",
            "多使用公共交通工具，减少交通支出。",
            "可以自带零食和水，减少不必要的开支。"
        ]
    elif budget == '豪华':
        budget_tips = [
            "可以选择高星级酒店，享受优质服务。",
            "考虑包车或专车服务，提高出行舒适度。",
            "可以体验当地的高端餐厅和特色活动。"
        ]
    else:  # 中等
        budget_tips = [
            "选择性价比高的住宿，如中档酒店或民宿。",
            "根据实际情况选择交通方式，平衡便利性和成本。",
            "可以适当体验一些特色活动和餐厅，但不必样样都选最贵的。"
        ]

    # 组合所有建议
    tips = {
        "seasonal_tips": seasonal_tips,
        "itinerary_tips": itinerary_tips,
        "transportation_tips": transportation_tips,
        "food_tips": food_tips,
        "budget_tips": budget_tips
    }

    return success({'tips': tips}, 'Travel tips generated successfully (fallback method)')