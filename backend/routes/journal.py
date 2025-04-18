from flask import Blueprint, request, jsonify
from models.journal import TravelJournal
from utils.database import db
import os
from datetime import datetime
from werkzeug.utils import secure_filename

journal_bp = Blueprint('journal', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'mov'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@journal_bp.route('', methods=['POST'])
def create_journal():
    try:
        # 获取表单数据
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
        
        # 创建日志记录
        journal = TravelJournal(
            user_id=user_id,
            title=title,
            location=location,
            content=content,
            images=images,
            videos=videos
        )
        
        db.session.add(journal)
        db.session.commit()
        
        return jsonify({
            'message': 'Journal created successfully',
            'journal_id': journal.id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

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

@journal_bp.route('/<int:journal_id>', methods=['GET'])
def get_journal_detail(journal_id):
    try:
        journal = TravelJournal.query.get_or_404(journal_id)
        return jsonify({
            'id': journal.id,
            'title': journal.title,
            'location': journal.location,
            'content': journal.content,
            'created_at': journal.created_at.isoformat(),
            'images': journal.images,
            'videos': journal.videos
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 404