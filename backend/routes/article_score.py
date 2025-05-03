from flask import Blueprint, request, jsonify
from models.article import ArticleScore
from services.article_score_service import ArticleScoreService

article_score_bp = Blueprint('article_score', __name__)

@article_score_bp.route('', methods=['POST'])
@article_score_bp.route('/set_score', methods=['POST'])  # 保留旧路由以兼容性
def set_score():
    """
    Set score for an article
    """
    try:
        data = request.get_json()

        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        user_id = data.get('user_id')
        article_id = data.get('article_id')
        score = data.get('score')

        if not user_id or not article_id or score is None:
            return jsonify({'error': 'Missing required fields'}), 400

        # Initialize service
        service = ArticleScoreService()

        # Set score
        success = service.set_score(user_id, article_id, score)

        if not success:
            return jsonify({'error': 'Failed to set score'}), 500

        return jsonify({'message': 'Score set successfully'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@article_score_bp.route('/get_average_score/<int:article_id>', methods=['GET'])
def get_average_score(article_id):
    """
    Get average score for an article
    """
    try:
        # Initialize service
        service = ArticleScoreService()

        # Get average score
        average_score = service.get_average_score(article_id)

        return jsonify({'average_score': average_score}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
