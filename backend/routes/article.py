from flask import Blueprint, request, jsonify, current_app
from models.article import Article, ArticleScore, ArticleFavorite
from models.user import User
from models.location import Location
from services.article_service import ArticleService
from utils.database import db
from utils.response import success, error, unauthorized
import json
import os
import uuid
import traceback
from werkzeug.utils import secure_filename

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

        # Get user and location information
        user_ids = [article.user_id for article in articles]
        location_ids = [article.location_id for article in articles if article.location_id]

        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()}

        # Build response
        result = []
        for article in articles:
            result.append({
                'article_id': article.article_id,
                'user_id': article.user_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'title': article.title,
                'location_id': article.location_id,
                'location_name': locations[article.location_id].name if article.location_id and article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                'image_url': article.image_url,
                'video_url': article.video_url,
                'created_at': article.created_at.isoformat() if article.created_at else None,
                'updated_at': article.updated_at.isoformat() if article.updated_at else None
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
            location_id = request.form.get('location_id')

            # 检查必填字段
            if not user_id or not title or not content or not location_id:
                return error('Missing required fields')

            # 初始化服务
            service = ArticleService()

            # 添加文章
            article_id = service.add_article(int(user_id), title, content, int(location_id))

            if not article_id:
                return error('Failed to add article')

            # 处理图片和视频
            article = Article.query.get(article_id)

            # 处理图片
            if 'image' in request.files:
                image_file = request.files['image']
                if image_file and image_file.filename:
                    # 检查文件类型
                    allowed_extensions = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
                    if '.' in image_file.filename and \
                       image_file.filename.rsplit('.', 1)[1].lower() in allowed_extensions:
                        # 生成唯一文件名
                        filename = f"image_{article_id}_{uuid.uuid4().hex}.{image_file.filename.rsplit('.', 1)[1].lower()}"

                        # 确保上传目录存在
                        upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'images')
                        os.makedirs(upload_folder, exist_ok=True)

                        # 保存文件
                        file_path = os.path.join(upload_folder, filename)
                        image_file.save(file_path)

                        # 更新文章
                        article.image_url = f"/uploads/images/{filename}"

            # 处理视频
            if 'video' in request.files:
                video_file = request.files['video']
                if video_file and video_file.filename:
                    # 检查文件类型
                    allowed_extensions = {'mp4', 'webm', 'ogg', 'mov'}
                    if '.' in video_file.filename and \
                       video_file.filename.rsplit('.', 1)[1].lower() in allowed_extensions:
                        # 生成唯一文件名
                        filename = f"video_{article_id}_{uuid.uuid4().hex}.{video_file.filename.rsplit('.', 1)[1].lower()}"

                        # 确保上传目录存在
                        upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'videos')
                        os.makedirs(upload_folder, exist_ok=True)

                        # 保存文件
                        file_path = os.path.join(upload_folder, filename)
                        video_file.save(file_path)

                        # 更新文章
                        article.video_url = f"/uploads/videos/{filename}"

            # 保存更改
            db.session.commit()

            return success({
                'article_id': article_id,
                'image_url': article.image_url,
                'video_url': article.video_url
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
            location_id = data.get('location_id')
            image_url = data.get('image_url')  # 新增图片URL字段
            video_url = data.get('video_url')  # 新增视频URL字段

            if not user_id or not title or not content or not location_id:
                return error('Missing required fields')

            # 初始化服务
            service = ArticleService()

            # 添加文章
            article_id = service.add_article(user_id, title, content, location_id)

            if not article_id:
                return error('Failed to add article')

            # 如果提供了图片或视频URL，更新文章
            if image_url or video_url:
                article = Article.query.get(article_id)
                if article:
                    if image_url:
                        article.image_url = image_url
                    if video_url:
                        article.video_url = video_url
                    db.session.commit()

            return success({'article_id': article_id}, 'Article added successfully')

    except Exception as e:
        db.session.rollback()
        return error(str(e))

@article_bp.route('/<int:article_id>', methods=['GET'])
def get_article(article_id):
    """
    Get article by ID
    Equivalent to Java's ArticleController.getArticle()
    """
    try:
        # Initialize service
        service = ArticleService()

        # Get article
        article = service.get_article(article_id)

        if not article:
            return error('Article not found', 404)

        return success(article, 'Article retrieved successfully')

    except Exception as e:
        return error(str(e))

@article_bp.route('/content/<int:article_id>', methods=['GET'])
def get_article_content(article_id):
    """
    Get article content by ID
    Equivalent to Java's ArticleController.getContent()
    """
    try:
        # Initialize service
        service = ArticleService()

        # Get article
        article = service.get_article(article_id)

        if not article:
            return error('Article not found', 404)

        # Return only the content
        return success({'content': article['content']}, 'Article content retrieved successfully')

    except Exception as e:
        return error(str(e))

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
        location_id = data.get('location_id')
        image_url = data.get('image_url')
        video_url = data.get('video_url')

        if not user_id or not title or not content or not location_id:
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
        article.location_id = location_id

        # Update image and video URLs if provided
        if image_url:
            article.image_url = image_url
        if video_url:
            article.video_url = video_url

        db.session.commit()

        return success({}, 'Article updated successfully')

    except Exception as e:
        db.session.rollback()
        return error(str(e))

@article_bp.route('/recommend/<int:user_id>', methods=['GET'])
def recommend_articles(user_id):
    """
    Recommend articles for a user
    """
    try:
        # Get all article scores
        article_scores = ArticleScore.query.all()

        # Create user-item-rating map for collaborative filtering
        user_item_ratings = {}
        for score in article_scores:
            if score.user_id not in user_item_ratings:
                user_item_ratings[score.user_id] = {}
            user_item_ratings[score.user_id][score.article_id] = int(score.score)

        recommended_articles = []

        # If user has ratings and there are other users with ratings, use collaborative filtering
        if user_id in user_item_ratings and len(user_item_ratings) > 1:
            from utils.user_based_cf import UserBasedCF

            # Get recommendations using collaborative filtering
            cf = UserBasedCF(user_item_ratings)
            cf_recommendations = cf.recommend(user_id)

            # Get recommended articles
            if cf_recommendations:
                article_ids = [rec[0] for rec in cf_recommendations]
                cf_articles = Article.query.filter(Article.article_id.in_(article_ids)).all()
                recommended_articles.extend(cf_articles)

        # If not enough recommendations from CF, add articles from user's browsed locations
        if len(recommended_articles) < 10:
            from models.location import LocationBrowseCount

            # Get user's location browse history
            browse_counts = LocationBrowseCount.query.filter_by(user_id=user_id).order_by(
                LocationBrowseCount.count.desc()).limit(5).all()

            location_ids = [bc.location_id for bc in browse_counts]

            # Get articles from these locations
            if location_ids:
                existing_ids = [article.article_id for article in recommended_articles]
                location_articles = Article.query.filter(
                    Article.location_id.in_(location_ids),
                    ~Article.article_id.in_(existing_ids)
                ).order_by(Article.popularity.desc()).limit(10 - len(recommended_articles)).all()

                recommended_articles.extend(location_articles)

        # If still not enough articles, add popular ones
        if len(recommended_articles) < 10:
            existing_ids = [article.article_id for article in recommended_articles]

            popular_articles = Article.query.filter(
                ~Article.article_id.in_(existing_ids)
            ).order_by(Article.popularity.desc()).limit(10 - len(recommended_articles)).all()

            recommended_articles.extend(popular_articles)

        # Get user and location information
        user_ids = [article.user_id for article in recommended_articles]
        location_ids = [article.location_id for article in recommended_articles if article.location_id]

        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()}

        # Build response
        result = []
        for article in recommended_articles:
            result.append({
                'article_id': article.article_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'title': article.title,
                'location_name': locations[article.location_id].name if article.location_id and article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation
            })

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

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
            locations = Location.query.filter(Location.name.like(f'%{location_name}%')).all()
            location_ids = [location.location_id for location in locations]
            articles = Article.query.filter(Article.location_id.in_(location_ids)).all()

        # Get user and location information
        user_ids = [article.user_id for article in articles]
        location_ids = [article.location_id for article in articles]

        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()}

        # Build response
        result = []
        for article in articles:
            result.append({
                'article_id': article.article_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'title': article.title,
                'location_name': locations[article.location_id].name if article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                'image_url': article.image_url,
                'created_at': article.created_at.isoformat() if article.created_at else None
            })

        return success({'articles': result}, 'Articles retrieved successfully')

    except Exception as e:
        return error(str(e))

@article_bp.route('/getArticleByTitle', methods=['GET'])
def get_article_by_title():
    """
    Get articles by title
    Equivalent to Java's ArticleController.getArticleByTitle()
    """
    try:
        title = request.args.get('title')

        if not title:
            return jsonify({'error': 'Missing title parameter'}), 400

        # Search by title
        articles = Article.query.filter(Article.title.like(f'%{title}%')).all()

        # Get user and location information
        user_ids = [article.user_id for article in articles]
        location_ids = [article.location_id for article in articles]

        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()}

        # Build response
        result = []
        for article in articles:
            result.append({
                'article_id': article.article_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'title': article.title,
                'location_name': locations[article.location_id].name if article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation
            })

        if not result:
            return jsonify({'error': 'No such article'}), 404

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@article_bp.route('/getArticleByLocation', methods=['GET'])
def get_article_by_location():
    """
    Get articles by location
    Equivalent to Java's ArticleController.getArticleByLocation()
    """
    try:
        location_name = request.args.get('location')

        if not location_name:
            return jsonify({'error': 'Missing location parameter'}), 400

        # Search by location
        locations = Location.query.filter(Location.name.like(f'%{location_name}%')).all()

        if not locations:
            return jsonify({'error': 'No such location'}), 404

        location_ids = [location.location_id for location in locations]
        articles = Article.query.filter(Article.location_id.in_(location_ids)).all()

        # Get user and location information
        user_ids = [article.user_id for article in articles]

        users = {user.user_id: user for user in User.query.filter(User.user_id.in_(user_ids)).all()}
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()}

        # Build response
        result = []
        for article in articles:
            result.append({
                'article_id': article.article_id,
                'username': users[article.user_id].username if article.user_id in users else None,
                'title': article.title,
                'location_name': locations[article.location_id].name if article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation
            })

        if not result:
            return jsonify({'error': 'No articles for this location'}), 404

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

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

        # Get location information
        location_ids = [article.location_id for article in articles if article.location_id]
        locations = {loc.location_id: loc for loc in Location.query.filter(Location.location_id.in_(location_ids)).all()} if location_ids else {}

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

            result.append({
                'article_id': article.article_id,
                'user_id': article.user_id,
                'title': article.title,
                'content': content,  # 使用解压后的内容
                'location_id': article.location_id,
                'location_name': locations[article.location_id].name if article.location_id and article.location_id in locations else None,
                'popularity': article.popularity,
                'evaluation': article.evaluation,
                'image_url': article.image_url,
                'video_url': article.video_url,
                'created_at': article.created_at.isoformat() if article.created_at else None,
                'updated_at': article.updated_at.isoformat() if article.updated_at else None
            })

        return success(result, 'User articles retrieved successfully')

    except Exception as e:
        print(f"Error in get_user_articles: {e}")
        import traceback
        traceback.print_exc()
        return error(str(e))

@article_bp.route('/search_word', methods=['POST'])
def search_word():
    """
    Search for a word in article content
    """
    try:
        data = request.get_json()

        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        text = data.get('text')
        word = data.get('word')

        if not text or not word:
            return jsonify({'error': 'Missing required fields'}), 400

        # Import Boyer-Moore algorithm
        from utils.boyer_moore_chinese import BoyerMooreChinese

        # Search for word in text
        boyer_moore = BoyerMooreChinese(word)
        positions = boyer_moore.search_all(text)

        if not positions:
            return jsonify({'error': 'No such word'}), 404

        # Build response
        result = []
        word_length = len(word)
        for pos in positions:
            result.append({
                'start': pos,
                'end': pos + word_length
            })

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
