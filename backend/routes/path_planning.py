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
        "end_id": 终点ID,
        "strategy": 0(最短距离)/1(最短时间)
    }
    """
    data = request.get_json()
    start_id = data.get('start_id')
    end_id = data.get('end_id')
    strategy = data.get('strategy', 0)
    
    if not start_id or not end_id:
        return jsonify({'error': '缺少起点或终点ID'}), 400
    
    service = PathPlanningService()
    if strategy == 0:
        result = service.get_shortest_path(start_id, end_id)
    else:
        result = service.get_fastest_path(start_id, end_id)
    
    if 'error' in result:
        return jsonify(result), 400
    
    return jsonify({
        'path': result['path'],
        'distance': result['distance'],
        'time': result.get('time', 0),
        'strategy': strategy
    })