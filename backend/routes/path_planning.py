"""
路径规划路由
"""
from flask import Blueprint, request, jsonify

from ..services.path_planning_service import PathPlanningService

bp = Blueprint('path_planning', __name__, url_prefix='/api/path')

@bp.route('/plan', methods=['POST'])
def plan_path():
    """
    路径规划接口
    {
        "start_id": 起点ID,
        "end_id": 终点ID
    }
    """
    data = request.get_json()
    start_id = data.get('start_id')
    end_id = data.get('end_id')
    
    if not start_id or not end_id:
        return jsonify({'error': '缺少起点或终点ID'}), 400
    
    service = PathPlanningService()
    result = service.get_shortest_path(start_id, end_id)
    
    if 'error' in result:
        return jsonify(result), 400
    
    return jsonify(result)