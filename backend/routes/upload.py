from flask import Blueprint, request, jsonify, current_app
import os
import uuid
from werkzeug.utils import secure_filename
from utils.response import success, error

upload_bp = Blueprint('upload', __name__)

# 允许的文件类型
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'webm', 'ogg', 'mov'}

# 文件大小限制（50MB）
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB in bytes

def allowed_image(filename):
    """检查是否是允许的图片文件类型"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS

def allowed_video(filename):
    """检查是否是允许的视频文件类型"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_VIDEO_EXTENSIONS

def get_unique_filename(filename):
    """生成唯一的文件名"""
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    return f"{uuid.uuid4().hex}.{ext}"

@upload_bp.route('/avatar', methods=['POST'])
def upload_avatar():
    """上传用户头像"""
    if 'file' not in request.files:
        return error('No file part')
    
    file = request.files['file']
    
    if file.filename == '':
        return error('No selected file')
    
    if not allowed_image(file.filename):
        return error('File type not allowed. Allowed types: ' + ', '.join(ALLOWED_IMAGE_EXTENSIONS))
    
    if request.content_length > MAX_FILE_SIZE:
        return error(f'File too large. Maximum size: {MAX_FILE_SIZE / (1024 * 1024)}MB')
    
    filename = get_unique_filename(secure_filename(file.filename))
    upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'avatars')
    
    # 确保上传目录存在
    os.makedirs(upload_folder, exist_ok=True)
    
    file_path = os.path.join(upload_folder, filename)
    file.save(file_path)
    
    # 返回文件URL
    file_url = f"/uploads/avatars/{filename}"
    
    return success({'url': file_url}, 'Avatar uploaded successfully')

@upload_bp.route('/image', methods=['POST'])
def upload_image():
    """上传文章图片"""
    if 'file' not in request.files:
        return error('No file part')
    
    file = request.files['file']
    
    if file.filename == '':
        return error('No selected file')
    
    if not allowed_image(file.filename):
        return error('File type not allowed. Allowed types: ' + ', '.join(ALLOWED_IMAGE_EXTENSIONS))
    
    if request.content_length > MAX_FILE_SIZE:
        return error(f'File too large. Maximum size: {MAX_FILE_SIZE / (1024 * 1024)}MB')
    
    filename = get_unique_filename(secure_filename(file.filename))
    upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'images')
    
    # 确保上传目录存在
    os.makedirs(upload_folder, exist_ok=True)
    
    file_path = os.path.join(upload_folder, filename)
    file.save(file_path)
    
    # 返回文件URL
    file_url = f"/uploads/images/{filename}"
    
    return success({'url': file_url}, 'Image uploaded successfully')

@upload_bp.route('/video', methods=['POST'])
def upload_video():
    """上传文章视频"""
    if 'file' not in request.files:
        return error('No file part')
    
    file = request.files['file']
    
    if file.filename == '':
        return error('No selected file')
    
    if not allowed_video(file.filename):
        return error('File type not allowed. Allowed types: ' + ', '.join(ALLOWED_VIDEO_EXTENSIONS))
    
    if request.content_length > MAX_FILE_SIZE:
        return error(f'File too large. Maximum size: {MAX_FILE_SIZE / (1024 * 1024)}MB')
    
    filename = get_unique_filename(secure_filename(file.filename))
    upload_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], 'videos')
    
    # 确保上传目录存在
    os.makedirs(upload_folder, exist_ok=True)
    
    file_path = os.path.join(upload_folder, filename)
    file.save(file_path)
    
    # 返回文件URL
    file_url = f"/uploads/videos/{filename}"
    
    return success({'url': file_url}, 'Video uploaded successfully')
