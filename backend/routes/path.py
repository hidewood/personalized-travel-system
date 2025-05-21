from flask import Blueprint, request, jsonify, current_app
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

        # 使用 'start_id' in data 检查参数是否存在，而不是检查值是否为真
        if 'start_id' not in data:
            return jsonify({'error': 'Missing start_id parameter'}), 400

        start_id = data.get('start_id')

        # Check if it's a single destination or multiple destinations
        # 支持多种参数名称，但要正确处理值为0的情况
        dest_id = None
        if 'dest_id' in data:
            dest_id = data.get('dest_id')
        elif 'end_id' in data:
            dest_id = data.get('end_id')

        dest_ids = []
        if 'dest_ids' in data:
            dest_ids = data.get('dest_ids')
        elif 'destinations' in data:
            dest_ids = data.get('destinations')

        # 确保 dest_ids 是列表
        if dest_ids and not isinstance(dest_ids, list):
            try:
                dest_ids = [int(dest_ids)]
            except (ValueError, TypeError):
                return jsonify({'error': 'Invalid destinations format'}), 400

        # 检查是否提供了目的地参数
        if dest_id is None and not dest_ids:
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
    current_app.logger.info("spots API被调用")
    print("spots API被调用")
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
            keyword = data.get('keyword')
            name = data.get('name')
            print(f"POST请求参数: x={x}, y={y}, distance={distance}, type={type_val}, keyword={keyword}, name={name}")
        else:
            x = request.args.get('x')
            y = request.args.get('y')
            distance = request.args.get('distance', 1000)  # Default 1000 meters
            type_val = request.args.get('type')
            keyword = request.args.get('keyword')
            name = request.args.get('name')
            print(f"GET请求参数: x={x}, y={y}, distance={distance}, type={type_val}, keyword={keyword}, name={name}")

        if not x or not y:
            print("错误: 缺少坐标参数")
            return jsonify({'error': 'Missing coordinates'}), 400

        try:
            x = int(x)
            y = int(y)
            distance = int(distance)
        except ValueError as e:
            print(f"参数转换错误: {str(e)}")
            return jsonify({'error': f'Invalid parameter format: {str(e)}'}), 400

        print(f"处理后的参数: x={x}, y={y}, distance={distance}, type={type_val}")

        # 检查数据库中的顶点总数
        vertex_count = Vertex.query.count()
        print(f"数据库中顶点总数: {vertex_count}")

        # Query vertices that are spots (type between 2 and 11)
        query = Vertex.query

        if type_val is not None:
            # 如果type_val是字符串，尝试转换为整数
            if isinstance(type_val, str) and type_val.isdigit():
                type_val = int(type_val)
                print(f"类型参数转换为整数: {type_val}")
            # 如果type_val是整数，直接使用
            if isinstance(type_val, int):
                print(f"按类型 {type_val} 过滤")
                query = query.filter(Vertex.type == type_val)
            else:
                print("使用默认类型范围过滤 (2-11)")
                query = query.filter(Vertex.type >= 2, Vertex.type <= 11)
        else:
            print("使用默认类型范围过滤 (2-11)")
            query = query.filter(Vertex.type >= 2, Vertex.type <= 11)

        # 如果提供了名称参数，按名称模糊匹配（改为模糊匹配以提高查询成功率）
        if name:
            print(f"按名称 '{name}' 模糊匹配")

            # 获取所有顶点，用于手动匹配
            all_vertices = Vertex.query.all()
            print(f"数据库中共有 {len(all_vertices)} 个顶点")

            # 手动查找所有包含搜索词的顶点
            matching_vertices = []
            for v in all_vertices:
                if v.label and name.lower() in v.label.lower():
                    matching_vertices.append(v)
                    print(f"  - 匹配顶点: ID: {v.vertex_id}, 名称: {v.label}, 类型: {v.type}")

            print(f"手动匹配找到 {len(matching_vertices)} 个包含 '{name}' 的顶点")

            # 使用手动匹配的结果替代查询
            if matching_vertices:
                # 获取匹配顶点的ID列表
                matching_ids = [v.vertex_id for v in matching_vertices]

                # 使用IN操作符查询这些ID
                from sqlalchemy import or_
                query = Vertex.query.filter(Vertex.vertex_id.in_(matching_ids))

                # 如果有类型过滤，应用类型过滤
                if type_val is not None:
                    query = query.filter(Vertex.type == type_val)
            else:
                # 如果手动匹配没有找到结果，使用原来的模糊匹配
                query = query.filter(Vertex.label.ilike(f'%{name}%'))

            # 打印查询结果数量
            result_count = query.count()
            print(f"最终查询结果数量: {result_count}")

            # 如果仍然没有找到结果，尝试更宽松的匹配
            if result_count == 0:
                print("没有找到匹配的结果，尝试更宽松的匹配...")
                # 将名称拆分为单词，只要包含任一单词就匹配
                words = name.split()
                if len(words) > 1:
                    print(f"拆分名称为单词: {words}")
                    # 重置查询
                    query = Vertex.query
                    if type_val is not None:
                        query = query.filter(Vertex.type == type_val)
                    else:
                        query = query.filter(Vertex.type >= 2, Vertex.type <= 11)

                    # 构建OR条件
                    conditions = [Vertex.label.ilike(f'%{word}%') for word in words]
                    query = query.filter(or_(*conditions))

                    # 打印查询结果数量
                    result_count = query.count()
                    print(f"宽松匹配后的结果数量: {result_count}")

        # 如果提供了关键词参数，按关键词模糊匹配
        elif keyword:
            print(f"按关键词 '{keyword}' 模糊匹配")
            query = query.filter(Vertex.label.ilike(f'%{keyword}%'))

        vertices = query.all()
        print(f"查询到 {len(vertices)} 个符合条件的顶点")

        # 打印一些顶点示例，用于调试
        if vertices:
            print(f"顶点示例: {vertices[0].to_dict()}")

        # 打印坐标范围，用于调试
        if vertices:
            x_values = [v.x for v in vertices]
            y_values = [v.y for v in vertices]
            print(f"顶点x坐标范围: {min(x_values)} - {max(x_values)}")
            print(f"顶点y坐标范围: {min(y_values)} - {max(y_values)}")
            print(f"查询坐标: x={x}, y={y}")

        # Calculate distance and filter
        spots = []

        # 如果是按名称搜索，放宽距离限制
        distance_multiplier = 5 if name else 1
        adjusted_distance = distance * distance_multiplier

        print(f"原始距离限制: {distance}, 调整后的距离限制: {adjusted_distance}")

        for vertex in vertices:
            # Calculate Euclidean distance
            vertex_distance = int(((vertex.x - x) ** 2 + (vertex.y - y) ** 2) ** 0.5)

            # 打印距离计算过程，用于调试
            print(f"顶点 {vertex.vertex_id} ({vertex.label}) 距离计算: |({vertex.x},{vertex.y}) - ({x},{y})| = {vertex_distance}, 限制: {adjusted_distance}")

            # 使用调整后的距离限制
            if vertex_distance <= adjusted_distance:
                spots.append({
                    'vertex_id': vertex.vertex_id,
                    'name': vertex.label,
                    'x': vertex.x,
                    'y': vertex.y,
                    'type': vertex.type,
                    'distance': vertex_distance
                })
            elif name and vertex.label and name.lower() in vertex.label.lower():
                # 如果是按名称搜索，且名称匹配，即使超出距离也添加
                print(f"顶点 {vertex.vertex_id} ({vertex.label}) 名称匹配但超出距离范围，仍然添加")
                spots.append({
                    'vertex_id': vertex.vertex_id,
                    'name': vertex.label,
                    'x': vertex.x,
                    'y': vertex.y,
                    'type': vertex.type,
                    'distance': vertex_distance
                })

        print(f"距离过滤后剩余 {len(spots)} 个顶点")

        # Sort by distance
        spots.sort(key=lambda spot: spot['distance'])

        return jsonify(spots), 200
    except Exception as e:
        import traceback
        print(f"处理请求时发生错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@path_bp.route('/search-by-name', methods=['GET'])
def search_spots_by_name():
    """
    Search spots by name without distance limitation but with distance calculation
    """
    try:
        name = request.args.get('name')
        type_val = request.args.get('type')
        x = request.args.get('x')
        y = request.args.get('y')

        if not name:
            return jsonify({'error': 'Missing name parameter'}), 400

        print(f"按名称搜索场所API被调用: name={name}, type={type_val}, x={x}, y={y}")

        # 构建查询
        query = Vertex.query

        # 类型过滤
        if type_val is not None:
            if isinstance(type_val, str) and type_val.isdigit():
                type_val = int(type_val)
            if isinstance(type_val, int):
                query = query.filter(Vertex.type == type_val)
            else:
                query = query.filter(Vertex.type >= 2, Vertex.type <= 11)
        else:
            query = query.filter(Vertex.type >= 2, Vertex.type <= 11)

        # 名称过滤 - 使用不区分大小写的模糊匹配
        # 打印所有顶点的名称，用于调试
        all_vertices = Vertex.query.all()
        print(f"数据库中共有 {len(all_vertices)} 个顶点")

        # 打印包含搜索词的顶点
        matching_vertices = [v for v in all_vertices if name.lower() in v.label.lower()]
        print(f"包含 '{name}' 的顶点有 {len(matching_vertices)} 个:")
        for v in matching_vertices:
            print(f"  - ID: {v.vertex_id}, 名称: {v.label}, 类型: {v.type}")

        # 使用不区分大小写的模糊匹配
        query = query.filter(Vertex.label.ilike(f'%{name}%'))

        # 执行查询
        vertices = query.all()
        print(f"查询到 {len(vertices)} 个符合条件的顶点")

        # 打印查询结果
        for v in vertices:
            print(f"  - 查询结果: ID: {v.vertex_id}, 名称: {v.label}, 类型: {v.type}")

        # 转换为响应格式，计算距离
        spots = []

        # 如果提供了坐标，计算距离
        if x and y:
            try:
                x = int(x)
                y = int(y)

                for vertex in vertices:
                    # 计算欧几里得距离
                    vertex_distance = int(((vertex.x - x) ** 2 + (vertex.y - y) ** 2) ** 0.5)

                    spots.append({
                        'vertex_id': vertex.vertex_id,
                        'name': vertex.label,
                        'x': vertex.x,
                        'y': vertex.y,
                        'type': vertex.type,
                        'distance': vertex_distance  # 计算实际距离
                    })

                # 按距离排序
                spots.sort(key=lambda spot: spot['distance'])
            except ValueError:
                print(f"坐标转换错误: x={x}, y={y}")
                # 如果坐标转换失败，不计算距离
                for vertex in vertices:
                    spots.append({
                        'vertex_id': vertex.vertex_id,
                        'name': vertex.label,
                        'x': vertex.x,
                        'y': vertex.y,
                        'type': vertex.type,
                        'distance': 0  # 不计算距离
                    })
        else:
            # 如果没有提供坐标，不计算距离
            for vertex in vertices:
                spots.append({
                    'vertex_id': vertex.vertex_id,
                    'name': vertex.label,
                    'x': vertex.x,
                    'y': vertex.y,
                    'type': vertex.type,
                    'distance': 0  # 不计算距离
                })

        return jsonify(spots), 200
    except Exception as e:
        import traceback
        print(f"处理请求时发生错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@path_bp.route('/all-vertices', methods=['GET'])
def get_all_vertices():
    """
    Get all vertices without filtering
    """
    try:
        print("获取所有顶点API被调用")

        # 检查数据库中是否有顶点数据
        vertex_count = Vertex.query.count()
        print(f"数据库中顶点总数: {vertex_count}")

        if vertex_count == 0:
            return jsonify({'error': 'No vertices in database'}), 500

        # 限制返回数量以避免响应过大
        limit = min(int(request.args.get('limit', 100)), 1000)
        vertices = Vertex.query.limit(limit).all()

        result = []
        for vertex in vertices:
            result.append({
                'vertex_id': vertex.vertex_id,
                'name': vertex.label,
                'x': vertex.x,
                'y': vertex.y,
                'type': vertex.type
            })

        print(f"返回 {len(result)} 个顶点")
        return jsonify({
            'total': vertex_count,
            'returned': len(result),
            'vertices': result
        }), 200
    except Exception as e:
        import traceback
        print(f"处理请求时发生错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@path_bp.route('/vertex/<int:vertex_id>', methods=['GET'])
def get_vertex_by_id(vertex_id):
    """
    Get vertex information by ID

    Args:
        vertex_id: The ID of the vertex to retrieve

    Returns:
        Vertex information in JSON format
    """
    try:
        print(f"获取顶点信息API被调用，顶点ID: {vertex_id}")

        # 查询指定ID的顶点
        vertex = Vertex.query.get(vertex_id)

        # 如果顶点不存在，返回404错误
        if not vertex:
            print(f"顶点ID {vertex_id} 不存在")
            return jsonify({'error': f'Vertex with ID {vertex_id} not found'}), 404

        # 将顶点信息转换为字典
        vertex_info = vertex.to_dict()

        # 添加额外信息：相邻的顶点
        # 获取所有以该顶点为起点的边
        outgoing_edges = Edge.query.filter_by(src_id=vertex_id).all()
        # 获取所有以该顶点为终点的边
        incoming_edges = Edge.query.filter_by(dest_id=vertex_id).all()

        # 收集相邻顶点的ID
        connected_vertices = set()
        for edge in outgoing_edges:
            connected_vertices.add(edge.dest_id)
        for edge in incoming_edges:
            connected_vertices.add(edge.src_id)

        # 将相邻顶点的ID添加到结果中
        vertex_info['connected_vertices'] = list(connected_vertices)

        # 添加出边和入边信息
        vertex_info['outgoing_edges'] = [edge.to_dict() for edge in outgoing_edges]
        vertex_info['incoming_edges'] = [edge.to_dict() for edge in incoming_edges]

        print(f"成功获取顶点ID {vertex_id} 的信息")
        return jsonify(vertex_info), 200

    except Exception as e:
        import traceback
        print(f"处理请求时发生错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@path_bp.route('/vertices-by-ids', methods=['GET', 'POST'])
def get_vertices_by_ids():
    """
    Get information for multiple vertices by their IDs

    GET method: Use query parameter 'ids' with comma-separated vertex IDs
    POST method: Send a JSON object with an 'ids' array of vertex IDs

    Returns:
        Dictionary with vertex IDs as keys and vertex information as values
    """
    try:
        # 获取顶点ID列表
        vertex_ids = []

        if request.method == 'GET':
            # 从查询参数中获取ID列表
            ids_param = request.args.get('ids', '')
            if ids_param:
                try:
                    # 将逗号分隔的ID字符串转换为整数列表
                    vertex_ids = [int(id_str) for id_str in ids_param.split(',') if id_str.strip()]
                except ValueError:
                    return jsonify({'error': 'Invalid vertex ID format in query parameter'}), 400
        else:  # POST
            # 从请求体中获取ID列表
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400

            ids_array = data.get('ids', [])
            if not ids_array:
                return jsonify({'error': 'Missing ids parameter'}), 400

            if not isinstance(ids_array, list):
                return jsonify({'error': 'ids parameter must be an array'}), 400

            vertex_ids = ids_array

        print(f"批量获取顶点信息API被调用，顶点ID列表: {vertex_ids}")

        if not vertex_ids:
            return jsonify({'error': 'No vertex IDs provided'}), 400

        # 查询所有指定ID的顶点
        vertices = Vertex.query.filter(Vertex.vertex_id.in_(vertex_ids)).all()

        # 创建ID到顶点的映射
        vertex_map = {vertex.vertex_id: vertex for vertex in vertices}

        # 查询所有相关的边
        all_edges = Edge.query.filter(
            (Edge.src_id.in_(vertex_ids)) | (Edge.dest_id.in_(vertex_ids))
        ).all()

        # 创建顶点ID到出边和入边的映射
        outgoing_edges_map = {id: [] for id in vertex_ids}
        incoming_edges_map = {id: [] for id in vertex_ids}

        for edge in all_edges:
            if edge.src_id in vertex_ids:
                outgoing_edges_map[edge.src_id].append(edge)
            if edge.dest_id in vertex_ids:
                incoming_edges_map[edge.dest_id].append(edge)

        # 构建结果
        result = {}
        for vertex_id in vertex_ids:
            if vertex_id in vertex_map:
                vertex = vertex_map[vertex_id]
                vertex_info = vertex.to_dict()

                # 添加相邻顶点信息
                outgoing = outgoing_edges_map.get(vertex_id, [])
                incoming = incoming_edges_map.get(vertex_id, [])

                # 收集相邻顶点的ID
                connected_vertices = set()
                for edge in outgoing:
                    connected_vertices.add(edge.dest_id)
                for edge in incoming:
                    connected_vertices.add(edge.src_id)

                # 将相邻顶点的ID添加到结果中
                vertex_info['connected_vertices'] = list(connected_vertices)

                # 添加出边和入边信息
                vertex_info['outgoing_edges'] = [edge.to_dict() for edge in outgoing]
                vertex_info['incoming_edges'] = [edge.to_dict() for edge in incoming]

                result[str(vertex_id)] = vertex_info
            else:
                # 顶点不存在，添加错误信息
                result[str(vertex_id)] = {'error': f'Vertex with ID {vertex_id} not found'}

        print(f"成功获取 {len(result)} 个顶点的信息")
        return jsonify(result), 200

    except Exception as e:
        import traceback
        print(f"处理请求时发生错误: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500
