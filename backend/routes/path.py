from flask import Blueprint, request, jsonify
from services.path_planning_service import PathPlanningService
from models.path_planning import Vertex, Edge

path_bp = Blueprint('path', __name__)

@path_bp.route('/plan', methods=['POST'])
@path_bp.route('/plan_multi', methods=['POST'])  # 添加多目的地路径规划路由
def plan_path():
    """
    Plan a path between two points or multiple destinations
    """
    try:
        data = request.get_json()

        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        start_id = data.get('start_id')
        if not start_id:
            return jsonify({'error': 'Missing start_id parameter'}), 400

        # Check if it's a single destination or multiple destinations
        # 支持多种参数名称
        dest_id = data.get('dest_id') or data.get('end_id')
        dest_ids = data.get('dest_ids') or data.get('destinations', [])

        # 确保 dest_ids 是列表
        if dest_ids and not isinstance(dest_ids, list):
            try:
                dest_ids = [int(dest_ids)]
            except (ValueError, TypeError):
                return jsonify({'error': 'Invalid destinations format'}), 400

        if not dest_id and not dest_ids:
            return jsonify({'error': 'Missing destination parameter'}), 400

        # Get strategy (0: shortest distance, 1: shortest time, 2: rideable)
        strategy = data.get('strategy', 0)

        # Get algorithm (auto, held_karp, simulated_annealing, simple)
        algorithm = data.get('algorithm', 'auto')

        # Initialize service
        service = PathPlanningService()

        # Plan path
        if dest_id:
            # Single destination
            result = service.get_shortest_path(start_id, dest_id, strategy)

            # 添加顶点信息
            if 'path' in result and not 'error' in result:
                vertex_ids = result['path']
                vertices = Vertex.query.filter(Vertex.vertex_id.in_(vertex_ids)).all()
                result['vertexes'] = [vertex.to_dict() for vertex in vertices]

                # 确保响应格式
                if 'strategy' not in result:
                    result['strategy'] = strategy
        else:
            # Multiple destinations
            result = service.get_multi_destination_path(start_id, dest_ids, strategy, algorithm)

            # 添加顶点信息
            if 'path' in result and not 'error' in result:
                vertex_ids = result['path']
                vertices = Vertex.query.filter(Vertex.vertex_id.in_(vertex_ids)).all()
                result['vertexes'] = [vertex.to_dict() for vertex in vertices]

                # 确保响应格式
                if 'strategy' not in result:
                    result['strategy'] = strategy

        if 'error' in result:
            return jsonify(result), 400

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@path_bp.route('/vertices', methods=['GET'])
@path_bp.route('/vertexes', methods=['GET'])  # 添加额外的路由以匹配测试用例
def get_vertices():
    """
    Get all vertices
    """
    try:
        vertices = Vertex.query.all()
        return jsonify([vertex.to_dict() for vertex in vertices]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@path_bp.route('/edges', methods=['GET'])
def get_edges():
    """
    Get all edges
    """
    try:
        edges = Edge.query.all()
        return jsonify([edge.to_dict() for edge in edges]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@path_bp.route('/spots', methods=['GET', 'POST'])
def get_spots():
    """
    Get spots near a location
    """
    try:
        # Handle both GET and POST methods
        if request.method == 'POST':
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400

            x = data.get('x')
            y = data.get('y')
            distance = data.get('distance', 1000)  # Default 1000 meters
            type_val = data.get('type')
        else:
            x = request.args.get('x')
            y = request.args.get('y')
            distance = request.args.get('distance', 1000)  # Default 1000 meters
            type_val = request.args.get('type')

        if not x or not y:
            return jsonify({'error': 'Missing coordinates'}), 400

        x = int(x)
        y = int(y)
        distance = int(distance)

        # Query vertices that are spots (type between 2 and 11)
        query = Vertex.query

        if type_val is not None:
            # 如果type_val是字符串，尝试转换为整数
            if isinstance(type_val, str) and type_val.isdigit():
                type_val = int(type_val)
            # 如果type_val是整数，直接使用
            if isinstance(type_val, int):
                query = query.filter(Vertex.type == type_val)
            else:
                query = query.filter(Vertex.type >= 2, Vertex.type <= 11)
        else:
            query = query.filter(Vertex.type >= 2, Vertex.type <= 11)

        vertices = query.all()

        # Calculate distance and filter
        spots = []
        for vertex in vertices:
            # Calculate Euclidean distance
            vertex_distance = int(((vertex.x - x) ** 2 + (vertex.y - y) ** 2) ** 0.5)

            if vertex_distance <= distance:
                spots.append({
                    'vertex_id': vertex.vertex_id,
                    'name': vertex.label,
                    'x': vertex.x,
                    'y': vertex.y,
                    'type': vertex.type,
                    'distance': vertex_distance
                })

        # Sort by distance
        spots.sort(key=lambda spot: spot['distance'])

        return jsonify(spots), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
