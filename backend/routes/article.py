from flask import Blueprint, request, jsonify, current_app
from models.article import Article, ArticleFavorite
from models.user import User
from models.location import Location
from models.article_like import ArticleLike
from models.article_comment import ArticleComment
from services.article_service import ArticleService
from utils.database import db
from utils.response import success, error
import json
import os
import uuid

article_bp = Blueprint('article', __name__)

@article_bp.route('', methods=['GET'])
def get_articles():
    """
    Get all articles with pagination and sorting
    """
    try:
        # Get query parameters
        page = request.args.get('page', 1, type=int)
        size = request.args.get('size', 10, type=int)
        sort = request.args.get('sort', 'created_at')
        direction = request.args.get('direction', 'desc')

        # Validate sort field
        valid_sort_fields = ['created_at', 'popularity', 'evaluation']
        if sort not in valid_sort_fields:
            sort = 'created_at'

        # Validate direction
        if direction not in ['asc', 'desc']:
            direction = 'desc'

        # Build query
        query = Article.query

        # Apply sorting
        if direction == 'desc':
            query = query.order_by(getattr(Article, sort).desc())
        else:
            query = query.order_by(getattr(Article, sort).asc())

        # Apply pagination
        pagination = query.paginate(page=page, per_page=size, error_out=False)
        articles = pagination.items

        # Get user information
        user_ids = [article.user_id for article in articles]
        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}

        # 创建文章服务实例
        article_service = ArticleService()

        # Build response
        result = []
        for article in articles:
            # 解压文章内容
            try:
                huffman_codes = json.loads(article.huffman_codes) if article.huffman_codes else {}
                content = article_service.decompress_text(article.content, huffman_codes) if article.content else ""
            except Exception as e:
                print(f"Error decompressing article {article.article_id}: {e}")
                content = "内容解压失败"

            # 获取点赞、收藏和评论数量
            likes_count = ArticleLike.query.filter_by(article_id=article.article_id).count()
            favorites_count = ArticleFavorite.query.filter_by(article_id=article.article_id).count()
            comments_count = ArticleComment.query.filter_by(article_id=article.article_id).count()

            # 收集所有图片和视频URL
            image_urls = {
                'image_url': article.image_url,
                'image_url_2': article.image_url_2,
                'image_url_3': article.image_url_3,
                'image_url_4': article.image_url_4,
                'image_url_5': article.image_url_5,
                'image_url_6': article.image_url_6
            }

            video_urls = {
                'video_url': article.video_url,
                'video_url_2': article.video_url_2,
                'video_url_3': article.video_url_3
            }

            result.append({
                'article_id': article.article_id,
                'user_id': article.user_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'avatar': users[article.user_id].avatar if article.user_id in users else None,  # 添加用户头像
                'title': article.title,
                'content': content,  # 添加解压后的内容
                'location': article.location,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                **image_urls,
                **video_urls,
                'created_at': article.created_at.isoformat() if article.created_at else None,
                'updated_at': article.updated_at.isoformat() if article.updated_at else None,
                'likes_count': likes_count,
                'favorites_count': favorites_count,
                'comments_count': comments_count
            })

        return success({
            'articles': result,
            'total': pagination.total,
            'page': page,
            'size': size,
            'pages': pagination.pages
        }, 'Articles retrieved successfully')

    except Exception as e:
        return error(str(e))

@article_bp.route('', methods=['POST'])
def add_article():
    """
    Add a new article
    支持JSON和表单两种提交方式
    """
    try:
        # 检查是否是表单提交
        if request.content_type and 'multipart/form-data' in request.content_type:
            # 表单提交
            user_id = request.form.get('user_id')
            title = request.form.get('title')
            content = request.form.get('content')
            location = request.form.get('location')

            # 检查必填字段
            if not user_id or not title or not content or not location:
                return error('Missing required fields')

            # 初始化服务
            service = ArticleService()

            # 添加文章
            article_id = service.add_article(int(user_id), title, content, location)

            if not article_id:
                return error('Failed to add article')

            # 处理图片和视频
            article = Article.query.get(article_id)

            # 处理图片 - 支持多图片上传（最多6张）
            # 图片字段名称: image, image_2, image_3, image_4, image_5, image_6
            image_fields = ['image', 'image_2', 'image_3', 'image_4', 'image_5', 'image_6']
            allowed_image_extensions = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

            for i, field_name in enumerate(image_fields, 1):
                if field_name in request.files:
                    image_file = request.files[field_name]
                    if image_file and image_file.filename:
                        # 检查文件类型
                        if '.' in image_file.filename and \
                           image_file.filename.rsplit('.', 1)[1].lower() in allowed_image_extensions:
                            # 生成唯一文件名
                            filename = f"image_{article_id}_{i}_{uuid.uuid4().hex}.{image_file.filename.rsplit('.', 1)[1].lower()}"

                            # 确保上传目录存在
                            upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'images')
                            os.makedirs(upload_folder, exist_ok=True)

                            # 保存文件
                            file_path = os.path.join(upload_folder, filename)
                            image_file.save(file_path)

                            # 更新文章
                            if i == 1:
                                article.image_url = f"/uploads/images/{filename}"
                            else:
                                setattr(article, f"image_url_{i}", f"/uploads/images/{filename}")

            # 处理视频 - 支持多视频上传（最多3个）
            # 视频字段名称: video, video_2, video_3
            video_fields = ['video', 'video_2', 'video_3']
            allowed_video_extensions = {'mp4', 'webm', 'ogg', 'mov'}

            for i, field_name in enumerate(video_fields, 1):
                if field_name in request.files:
                    video_file = request.files[field_name]
                    if video_file and video_file.filename:
                        # 检查文件类型
                        if '.' in video_file.filename and \
                           video_file.filename.rsplit('.', 1)[1].lower() in allowed_video_extensions:
                            # 生成唯一文件名
                            filename = f"video_{article_id}_{i}_{uuid.uuid4().hex}.{video_file.filename.rsplit('.', 1)[1].lower()}"

                            # 确保上传目录存在
                            upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'videos')
                            os.makedirs(upload_folder, exist_ok=True)

                            # 保存文件
                            file_path = os.path.join(upload_folder, filename)
                            video_file.save(file_path)

                            # 更新文章
                            if i == 1:
                                article.video_url = f"/uploads/videos/{filename}"
                            else:
                                setattr(article, f"video_url_{i}", f"/uploads/videos/{filename}")

            # 保存更改
            db.session.commit()

            # 收集所有图片和视频URL
            image_urls = {
                'image_url': article.image_url,
                'image_url_2': article.image_url_2,
                'image_url_3': article.image_url_3,
                'image_url_4': article.image_url_4,
                'image_url_5': article.image_url_5,
                'image_url_6': article.image_url_6
            }

            video_urls = {
                'video_url': article.video_url,
                'video_url_2': article.video_url_2,
                'video_url_3': article.video_url_3
            }

            return success({
                'article_id': article_id,
                **image_urls,
                **video_urls
            }, 'Article added successfully')
        else:
            # JSON提交
            data = request.get_json()

            # 检查必填字段
            if not data:
                return error('No data provided')

            user_id = data.get('user_id')
            title = data.get('title')
            content = data.get('content')
            location = data.get('location')

            # 获取所有图片URL
            image_url = data.get('image_url')
            image_url_2 = data.get('image_url_2')
            image_url_3 = data.get('image_url_3')
            image_url_4 = data.get('image_url_4')
            image_url_5 = data.get('image_url_5')
            image_url_6 = data.get('image_url_6')

            # 获取所有视频URL
            video_url = data.get('video_url')
            video_url_2 = data.get('video_url_2')
            video_url_3 = data.get('video_url_3')

            if not user_id or not title or not content or not location:
                return error('Missing required fields')

            # 初始化服务
            service = ArticleService()

            # 添加文章
            article_id = service.add_article(user_id, title, content, location)

            if not article_id:
                return error('Failed to add article')

            # 更新文章的图片和视频URL
            article = Article.query.get(article_id)
            if article:
                # 更新图片URL
                if image_url:
                    article.image_url = image_url
                if image_url_2:
                    article.image_url_2 = image_url_2
                if image_url_3:
                    article.image_url_3 = image_url_3
                if image_url_4:
                    article.image_url_4 = image_url_4
                if image_url_5:
                    article.image_url_5 = image_url_5
                if image_url_6:
                    article.image_url_6 = image_url_6

                # 更新视频URL
                if video_url:
                    article.video_url = video_url
                if video_url_2:
                    article.video_url_2 = video_url_2
                if video_url_3:
                    article.video_url_3 = video_url_3

                db.session.commit()

            # 收集所有图片和视频URL
            image_urls = {
                'image_url': article.image_url,
                'image_url_2': article.image_url_2,
                'image_url_3': article.image_url_3,
                'image_url_4': article.image_url_4,
                'image_url_5': article.image_url_5,
                'image_url_6': article.image_url_6
            }

            video_urls = {
                'video_url': article.video_url,
                'video_url_2': article.video_url_2,
                'video_url_3': article.video_url_3
            }

            return success({
                'article_id': article_id,
                **image_urls,
                **video_urls
            }, 'Article added successfully')

    except Exception as e:
        db.session.rollback()
        return error(str(e))

@article_bp.route('/<int:article_id>', methods=['GET'])
def get_article(article_id):
    """
    Get article by ID
    Equivalent to Java's ArticleController.getArticle()

    Query parameters:
    - content_only: If set to 'true', only returns the article content
    - increment_popularity: If set to 'false', does not increment the popularity counter
    """
    try:
        # Check if only content is requested
        content_only = request.args.get('content_only', 'false').lower() == 'true'

        # Check if popularity should be incremented
        increment_popularity = request.args.get('increment_popularity', 'true').lower() == 'true'

        # Initialize service
        service = ArticleService()

        # Get article with the increment_popularity parameter
        article = service.get_article(article_id, increment_popularity)

        if not article:
            return error('Article not found', 404)

        # If only content is requested, return only the content
        if content_only:
            return success({'content': article['content']}, 'Article content retrieved successfully')

        return success(article, 'Article retrieved successfully')

    except Exception as e:
        return error(str(e))

# 路由已合并到 get_article 中，通过 content_only 参数控制是否只返回内容

@article_bp.route('/<int:article_id>', methods=['DELETE'])
def delete_article(article_id):
    """
    Delete article by ID
    Equivalent to Java's ArticleController.deleteArticle()
    """
    try:
        data = request.get_json()

        # Validate required fields
        if not data:
            return error('No data provided', 400)

        user_id = data.get('user_id')

        if not user_id:
            return error('Missing user_id parameter', 400)

        # Get article
        article = Article.query.get(article_id)

        if not article:
            return error('Article not found', 404)

        # Check if user is the owner
        if article.user_id != user_id:
            return error('Unauthorized', 403)

        # Delete article
        db.session.delete(article)
        db.session.commit()

        return success({}, 'Article deleted successfully')

    except Exception as e:
        db.session.rollback()
        return error(str(e))

@article_bp.route('/<int:article_id>', methods=['PUT'])
def update_article(article_id):
    """
    Update article by ID
    Equivalent to Java's ArticleController.updateArticle()
    """
    try:
        data = request.get_json()

        # Validate required fields
        if not data:
            return error('No data provided', 400)

        user_id = data.get('user_id')
        title = data.get('title')
        content = data.get('content')
        location = data.get('location')

        # 获取所有图片URL
        image_url = data.get('image_url')
        image_url_2 = data.get('image_url_2')
        image_url_3 = data.get('image_url_3')
        image_url_4 = data.get('image_url_4')
        image_url_5 = data.get('image_url_5')
        image_url_6 = data.get('image_url_6')

        # 获取所有视频URL
        video_url = data.get('video_url')
        video_url_2 = data.get('video_url_2')
        video_url_3 = data.get('video_url_3')

        if not user_id or not title or not content or not location:
            return error('Missing required fields', 400)

        # Get article
        article = Article.query.get(article_id)

        if not article:
            return error('Article not found', 404)

        # Check if user is the owner
        if article.user_id != user_id:
            return error('Unauthorized', 403)

        # Initialize service
        service = ArticleService()

        # Compress content using Huffman coding
        huffman_tree = service.build_huffman_tree(content)
        huffman_codes = service.generate_huffman_codes(huffman_tree)
        compressed_content = service.compress_text(content, huffman_codes)

        # Convert Huffman codes to JSON string
        import json
        huffman_codes_json = json.dumps(huffman_codes)

        # Update article
        article.title = title
        article.content = compressed_content
        article.huffman_codes = huffman_codes_json
        article.location = location

        # 更新图片URL
        if image_url:
            article.image_url = image_url
        if image_url_2:
            article.image_url_2 = image_url_2
        if image_url_3:
            article.image_url_3 = image_url_3
        if image_url_4:
            article.image_url_4 = image_url_4
        if image_url_5:
            article.image_url_5 = image_url_5
        if image_url_6:
            article.image_url_6 = image_url_6

        # 更新视频URL
        if video_url:
            article.video_url = video_url
        if video_url_2:
            article.video_url_2 = video_url_2
        if video_url_3:
            article.video_url_3 = video_url_3

        db.session.commit()

        # 收集所有图片和视频URL
        image_urls = {
            'image_url': article.image_url,
            'image_url_2': article.image_url_2,
            'image_url_3': article.image_url_3,
            'image_url_4': article.image_url_4,
            'image_url_5': article.image_url_5,
            'image_url_6': article.image_url_6
        }

        video_urls = {
            'video_url': article.video_url,
            'video_url_2': article.video_url_2,
            'video_url_3': article.video_url_3
        }

        return success({
            'article_id': article_id,
            **image_urls,
            **video_urls
        }, 'Article updated successfully')

    except Exception as e:
        db.session.rollback()
        return error(str(e))

# 路由已合并到 /recommend/articles/all 中，提供更完整的协同过滤推荐功能

@article_bp.route('/search', methods=['GET'])
def search_articles():
    """
    Search articles by title or location
    """
    try:
        title = request.args.get('title')
        location_name = request.args.get('location')

        if not title and not location_name:
            return error('Missing search parameters', 400)

        # Search by title
        if title:
            articles = Article.query.filter(Article.title.like(f'%{title}%')).all()
        # Search by location
        elif location_name:
            articles = Article.query.filter(Article.location.like(f'%{location_name}%')).all()

        # Get user information
        user_ids = [article.user_id for article in articles]
        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}

        # 创建文章服务实例
        article_service = ArticleService()

        # Build response
        result = []
        for article in articles:
            # 解压文章内容
            try:
                huffman_codes = json.loads(article.huffman_codes) if article.huffman_codes else {}
                content = article_service.decompress_text(article.content, huffman_codes) if article.content else ""
            except Exception as e:
                print(f"Error decompressing article {article.article_id}: {e}")
                content = "内容解压失败"

            # 获取点赞、收藏和评论数量
            likes_count = ArticleLike.query.filter_by(article_id=article.article_id).count()
            favorites_count = ArticleFavorite.query.filter_by(article_id=article.article_id).count()
            comments_count = ArticleComment.query.filter_by(article_id=article.article_id).count()

            # 收集所有图片和视频URL
            image_urls = {
                'image_url': article.image_url,
                'image_url_2': article.image_url_2,
                'image_url_3': article.image_url_3,
                'image_url_4': article.image_url_4,
                'image_url_5': article.image_url_5,
                'image_url_6': article.image_url_6
            }

            video_urls = {
                'video_url': article.video_url,
                'video_url_2': article.video_url_2,
                'video_url_3': article.video_url_3
            }

            result.append({
                'article_id': article.article_id,
                'user_id': article.user_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'avatar': users[article.user_id].avatar if article.user_id in users else None,  # 添加用户头像
                'title': article.title,
                'content': content,  # 添加解压后的内容
                'location': article.location,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                **image_urls,
                **video_urls,
                'created_at': article.created_at.isoformat() if article.created_at else None,
                'updated_at': article.updated_at.isoformat() if article.updated_at else None,
                'likes_count': likes_count,
                'favorites_count': favorites_count,
                'comments_count': comments_count
            })

        return success({'articles': result}, 'Articles retrieved successfully')

    except Exception as e:
        return error(str(e))

# 路由已合并到 /article/search 中，通过 title 参数搜索文章

# 路由已合并到 /article/search 中，通过 location 参数搜索文章

@article_bp.route('/update_popularity/<int:article_id>', methods=['POST'])
def update_popularity(article_id):
    """
    Update article popularity
    """
    try:
        # Get article
        article = Article.query.get(article_id)

        if not article:
            return jsonify({'error': 'Article not found'}), 404

        # Update popularity
        article.popularity += 1
        db.session.commit()

        return jsonify({'message': 'Article popularity updated successfully'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@article_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user_articles(user_id):
    """
    Get all articles by a specific user
    """
    try:
        # 创建文章服务实例
        article_service = ArticleService()

        # Get query parameters
        page = request.args.get('page', 1, type=int)
        size = request.args.get('size', 10, type=int)

        # Build query for user's articles
        query = Article.query.filter_by(user_id=user_id)

        # Apply sorting - newest first
        query = query.order_by(Article.created_at.desc())

        # Apply pagination
        pagination = query.paginate(page=page, per_page=size, error_out=False)
        articles = pagination.items

        # 不需要获取location信息，因为现在直接存储location字符串

        # 获取用户信息
        user = User.query.get(user_id)

        # Build response
        result = []
        for article in articles:
            # 解压文章内容
            try:
                huffman_codes = json.loads(article.huffman_codes) if article.huffman_codes else {}
                content = article_service.decompress_text(article.content, huffman_codes) if article.content else ""
            except Exception as e:
                print(f"Error decompressing article {article.article_id}: {e}")
                content = "内容解压失败"

            # 获取点赞、收藏和评论数量
            likes_count = ArticleLike.query.filter_by(article_id=article.article_id).count()
            favorites_count = ArticleFavorite.query.filter_by(article_id=article.article_id).count()
            comments_count = ArticleComment.query.filter_by(article_id=article.article_id).count()

            # 收集所有图片和视频URL
            image_urls = {
                'image_url': article.image_url,
                'image_url_2': article.image_url_2,
                'image_url_3': article.image_url_3,
                'image_url_4': article.image_url_4,
                'image_url_5': article.image_url_5,
                'image_url_6': article.image_url_6
            }

            video_urls = {
                'video_url': article.video_url,
                'video_url_2': article.video_url_2,
                'video_url_3': article.video_url_3
            }

            result.append({
                'article_id': article.article_id,
                'user_id': article.user_id,
                'username': user.username if user else None,
                'avatar': user.avatar if user else None,  # 添加用户头像
                'title': article.title,
                'content': content,  # 使用解压后的内容
                'location': article.location,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                **image_urls,
                **video_urls,
                'created_at': article.created_at.isoformat() if article.created_at else None,
                'updated_at': article.updated_at.isoformat() if article.updated_at else None,
                'likes_count': likes_count,
                'favorites_count': favorites_count,
                'comments_count': comments_count
            })

        return success(result, 'User articles retrieved successfully')

    except Exception as e:
        print(f"Error in get_user_articles: {e}")
        import traceback
        traceback.print_exc()
        return error(str(e))

# 此功能在前端实现更合适，已移除

@article_bp.route('/fuzzy_search', methods=['GET'])
def fuzzy_search_articles():
    """
    文章模糊查询 - 用于AI生成模块的自动完成
    """
    try:
        query = request.args.get('query', '').strip()
        limit = int(request.args.get('limit', 10))

        if not query:
            # 如果没有查询词，返回热门文章
            articles = Article.query.order_by(Article.popularity.desc()).limit(limit).all()
        else:
            # 模糊搜索文章标题和地点
            articles = Article.query.filter(
                db.or_(
                    Article.title.like(f'%{query}%'),
                    Article.location.like(f'%{query}%')
                )
            ).limit(limit).all()

        result = []
        for article in articles:
            result.append({
                'article_id': article.article_id,
                'title': article.title,
                'location': article.location,
                'popularity': article.popularity,
                'created_at': article.created_at.isoformat() if article.created_at else None
            })

        return success(result, 'Fuzzy search completed successfully')

    except Exception as e:
        return error(f'Error in fuzzy search: {str(e)}')
