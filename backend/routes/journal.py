from flask import Blueprint, request, jsonify
from models.journal import TravelJournal
from models.comment import Comment
from utils.database import db
import os
import zlib
from datetime import datetime
from werkzeug.utils import secure_filename
from utils.recommender.hybrid import calculate_hybrid_score
from services.search_service import SearchEngine

journal_bp = Blueprint('journal', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'mov'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# 创建日志记录
@journal_bp.route('', methods=['POST'])
def create_journal():
    try:
        title = request.form.get('title')
        location = request.form.get('location')
        content = request.form.get('content')
        user_id = request.form.get('user_id')

        # 处理文件上传
        images = []
        videos = []

        # 处理图片
        if 'images' in request.files:
            for file in request.files.getlist('images'):
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join('uploads', filename)
                    file.save(filepath)
                    images.append(filepath)

        # 处理视频
        if 'videos' in request.files:
            for file in request.files.getlist('videos'):
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join('uploads', filename)
                    file.save(filepath)
                    videos.append(filepath)

        # 内容压缩处理（新增）
        compressed_content = zlib.compress(content.encode('utf-8'), level=9)

        journal = TravelJournal(
            user_id=user_id,
            title=title,
            location=location,
            content=content,  # 保留原文
            compressed_content=compressed_content,  # 压缩存储
            images=images,
            videos=videos
        )

        db.session.add(journal)
        db.session.commit()

        # 创建后自动索引（新增）
        search_engine = SearchEngine()
        search_engine.index_journal(journal)

        return jsonify({
            'message': 'Journal created successfully',
            'journal_id': journal.id
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 增强搜索接口
@journal_bp.route('/search', methods=['GET'])
def search_journals():
    try:
        query = request.args.get('q')
        if not query:
            return jsonify({'error': 'Missing search query'}), 400

        engine = SearchEngine()
        results = engine.search(query)

        return jsonify({
            'count': len(results),
            'results': [{
                'id': r['id'],
                'title': r['title'],
                'highlight': r.get('highlight', {}).get('content', [''])[0]
            } for r in results]
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 获取所有日志记录
@journal_bp.route('', methods=['GET'])
def get_journals():
    try:
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({'error': 'Missing user_id parameter'}), 400

        journals = TravelJournal.query.filter_by(user_id=user_id).all()

        return jsonify([{
            'id': journal.id,
            'title': journal.title,
            'location': journal.location,
            'created_at': journal.created_at.isoformat(),
            'images': journal.images,
            'videos': journal.videos
        } for journal in journals]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 获取单个日志记录详情
@journal_bp.route('/<int:journal_id>', methods=['GET'])
def get_journal_detail(journal_id):
    try:
        journal = TravelJournal.query.get_or_404(journal_id)

        # 更新浏览量
        journal.views += 1
        db.session.commit()

        return jsonify({
            'id': journal.id,
            'title': journal.title,
            'content': zlib.decompress(journal.compressed_content).decode('utf-8') if journal.compressed_content else journal.content,
            'location': journal.location,
            'created_at': journal.created_at.isoformat(),
            'images': journal.images,
            'videos': journal.videos
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 404

# 更新日志记录
@journal_bp.route('/<int:journal_id>/rating', methods=['PUT'])
def rate_journal(journal_id):
    try:
        data = request.get_json()
        if 'score' not in data or 'user_id' not in data:
            return jsonify({'error': 'Missing score or user_id parameter'}), 400

        # 验证评分范围
        new_rating = float(data['score'])
        if new_rating < 0 or new_rating > 5:
            return jsonify({'error': 'Score must be between 0 and 5'}), 400

        journal = TravelJournal.query.get_or_404(journal_id)
        user_id = data['user_id']

        # 确保raters字段已初始化
        if journal.raters is None:
            journal.raters = []
            
        # 检查用户是否已评分
        existing_rating = next((r for r in journal.raters if r['user_id'] == user_id), None)
        
        if existing_rating:
            # 更新已有评分
            total_raters = journal.total_raters
            old_rating = existing_rating['rating']
            journal.average_rating = (journal.average_rating * total_raters - old_rating + new_rating) / total_raters
            existing_rating['rating'] = new_rating
        else:
            # 添加新评分
            journal.raters.append({'user_id': user_id, 'rating': new_rating})
            total_raters = journal.total_raters + 1
            average = (journal.average_rating * journal.total_raters + new_rating) / total_raters if journal.total_raters > 0 else new_rating
            journal.average_rating = average
            journal.total_raters = total_raters
            
        db.session.commit()

        return jsonify({
            'average_rating': round(journal.average_rating, 1),
            'total_raters': total_raters
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 此函数已在上面定义，这里删除重复定义

@journal_bp.route('/<int:journal_id>/comments', methods=['POST'])
def add_comment(journal_id):
    try:
        data = request.get_json()

        # 验证必要字段
        if not data or 'user_id' not in data or 'content' not in data:
            return jsonify({'error': 'Missing required fields'}), 400

        # 验证日志是否存在
        journal = TravelJournal.query.get_or_404(journal_id)

        new_comment = Comment(
            journal_id=journal_id,
            user_id=data['user_id'],
            content=data['content'],
            parent_id=data.get('parent_id')
        )
        db.session.add(new_comment)
        db.session.commit()

        return jsonify({
            'comment_id': new_comment.id,
            'created_at': new_comment.created_at.isoformat()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@journal_bp.route('/recommendations', methods=['GET'])
def get_recommendations():
    try:
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({'error': 'Missing user_id parameter'}), 400

        journals = TravelJournal.query.all()

        # 计算推荐分数
        sorted_journals = sorted(
            journals,
            key=lambda j: calculate_hybrid_score(j, user_id),
            reverse=True
        )

        # 取前10个结果
        top_journals = sorted_journals[:10] if len(sorted_journals) > 10 else sorted_journals

        return jsonify([{
            'id': j.id,
            'title': j.title,
            'score': round(calculate_hybrid_score(j, user_id), 2)  # 四舍五入到两位小数
        } for j in top_journals]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500