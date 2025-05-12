"""
Advanced recommendation routes using efficient search and sort algorithms
"""
from flask import Blueprint, request
from utils.response import success, error
from utils.recommendation_factory import RecommendationFactory
import time

advanced_recommend_bp = Blueprint('advanced_recommend', __name__)

@advanced_recommend_bp.route('/refresh-cache', methods=['POST'])
def refresh_cache():
    """
    Refresh the recommendation system cache
    """
    try:
        force = request.json.get('force', False) if request.json else False
        start_time = time.time()

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()
        recommendation_system.refresh_all_data(force=force)

        elapsed_time = time.time() - start_time

        return success({
            'message': 'Cache refreshed successfully',
            'elapsed_time': f'{elapsed_time:.2f} seconds'
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error refreshing cache: {str(e)}')

@advanced_recommend_bp.route('/collaborative', methods=['POST'])
def get_collaborative_recommendations():
    """
    Get collaborative filtering recommendations using efficient algorithms
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # Check if user exists
        if user_id not in recommendation_system.users:
            return error('User not found')

        # Get recommendations
        start_time = time.time()
        recommendations = recommendation_system.get_collaborative_filtering_recommendations(user_id, limit=limit)
        elapsed_time = time.time() - start_time

        # If no recommendations, return empty list
        if not recommendations:
            return success({
                'recommendations': [],
                'elapsed_time': f'{elapsed_time:.2f} seconds'
            }, 'No recommendations found')

        # Convert to response format
        result = []
        for location_id, score in recommendations:
            location = recommendation_system.locations.get(location_id)
            if location:
                location_dict = location.to_dict()
                location_dict['collaborative_score'] = round(score, 2)
                result.append(location_dict)

        return success({
            'recommendations': result,
            'elapsed_time': f'{elapsed_time:.2f} seconds'
        }, 'Collaborative recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving collaborative recommendations: {str(e)}')

@advanced_recommend_bp.route('/content', methods=['POST'])
def get_content_recommendations():
    """
    Get content-based recommendations using efficient algorithms
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # Check if user exists
        if user_id not in recommendation_system.users:
            return error('User not found')

        # Get recommendations
        start_time = time.time()
        recommendations = recommendation_system.get_content_based_recommendations(user_id, limit=limit)
        elapsed_time = time.time() - start_time

        # If no recommendations, return empty list
        if not recommendations:
            return success({
                'recommendations': [],
                'elapsed_time': f'{elapsed_time:.2f} seconds'
            }, 'No recommendations found')

        # Convert to response format
        result = []
        for location_id, score in recommendations:
            location = recommendation_system.locations.get(location_id)
            if location:
                location_dict = location.to_dict()
                location_dict['content_score'] = round(score, 2)
                result.append(location_dict)

        return success({
            'recommendations': result,
            'elapsed_time': f'{elapsed_time:.2f} seconds'
        }, 'Content-based recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving content-based recommendations: {str(e)}')

@advanced_recommend_bp.route('/hybrid', methods=['POST'])
def get_hybrid_recommendations():
    """
    Get hybrid recommendations using efficient algorithms
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)
        weights = data.get('weights', {
            'collaborative': 1.0,
            'content': 1.0,
            'popularity': 0.5
        })

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # Check if user exists
        if user_id not in recommendation_system.users:
            return error('User not found')

        # Get recommendations
        start_time = time.time()
        recommendations = recommendation_system.get_hybrid_recommendations(
            user_id, limit=limit, weights=weights
        )
        elapsed_time = time.time() - start_time

        # If no recommendations, return empty list
        if not recommendations:
            return success({
                'recommendations': [],
                'elapsed_time': f'{elapsed_time:.2f} seconds'
            }, 'No recommendations found')

        # Convert to response format
        result = []
        for location_id, score in recommendations:
            location = recommendation_system.locations.get(location_id)
            if location:
                location_dict = location.to_dict()
                location_dict['score'] = round(score, 2)
                result.append(location_dict)

        return success({
            'recommendations': result,
            'elapsed_time': f'{elapsed_time:.2f} seconds'
        }, 'Hybrid recommendations retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving hybrid recommendations: {str(e)}')

@advanced_recommend_bp.route('/similar-users', methods=['POST'])
def get_similar_users():
    """
    Get users similar to the given user
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']
        limit = data.get('limit', 10)

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # Check if user exists
        if user_id not in recommendation_system.users:
            return error('User not found')

        # Get similar users
        start_time = time.time()
        similar_users = recommendation_system.find_similar_users(user_id, limit=limit)
        elapsed_time = time.time() - start_time

        # If no similar users, return empty list
        if not similar_users:
            return success({
                'similar_users': [],
                'elapsed_time': f'{elapsed_time:.2f} seconds'
            }, 'No similar users found')

        # Convert to response format
        result = []
        for similar_user_id, similarity in similar_users:
            similar_user = recommendation_system.users.get(similar_user_id)
            if similar_user:
                result.append({
                    'user_id': similar_user.user_id,
                    'username': similar_user.username,
                    'similarity': round(similarity, 2)
                })

        return success({
            'similar_users': result,
            'elapsed_time': f'{elapsed_time:.2f} seconds'
        }, 'Similar users retrieved successfully')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error retrieving similar users: {str(e)}')

@advanced_recommend_bp.route('/performance-comparison', methods=['POST'])
def performance_comparison():
    """
    Compare performance between database-based and algorithm-based recommendations
    """
    try:
        data = request.get_json()

        if not data or 'user_id' not in data:
            return error('Missing user_id parameter')

        user_id = data['user_id']

        # Get recommendation system from factory
        recommendation_system = RecommendationFactory.get_algorithm_recommendation_system()

        # Check if user exists
        if user_id not in recommendation_system.users:
            return error('User not found')

        # Test database-based collaborative filtering
        from routes.recommend import get_collaborative_recommendations as db_collaborative
        db_start_time = time.time()
        db_result = db_collaborative()
        db_elapsed_time = time.time() - db_start_time

        # Test algorithm-based collaborative filtering
        algo_start_time = time.time()
        algo_recommendations = recommendation_system.get_collaborative_filtering_recommendations(user_id, limit=10)
        algo_elapsed_time = time.time() - algo_start_time

        # Convert algorithm recommendations to response format
        algo_result = []
        for location_id, score in algo_recommendations:
            location = recommendation_system.locations.get(location_id)
            if location:
                location_dict = location.to_dict()
                location_dict['collaborative_score'] = round(score, 2)
                algo_result.append(location_dict)

        return success({
            'database_based': {
                'elapsed_time': f'{db_elapsed_time:.2f} seconds',
                'recommendation_count': len(db_result.json.get('data', {}).get('recommendations', []))
            },
            'algorithm_based': {
                'elapsed_time': f'{algo_elapsed_time:.2f} seconds',
                'recommendation_count': len(algo_result)
            },
            'speedup': f'{db_elapsed_time / algo_elapsed_time:.2f}x' if algo_elapsed_time > 0 else 'N/A'
        }, 'Performance comparison completed')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return error(f'Error comparing performance: {str(e)}')
