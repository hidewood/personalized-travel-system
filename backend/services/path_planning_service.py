"""
路径规划服务
"""
from typing import List, Dict, Tuple
import heapq

from ..models.path_planning import db, ScenicSpot, PathRelation

class PathPlanningService:
    """路径规划服务类"""
    
    def __init__(self):
        self.graph = self._build_graph()
    
    def _build_graph(self) -> Dict[int, List[Tuple[int, float]]]:
        """构建图结构"""
        graph = {}
        
        # 获取所有景点
        spots = ScenicSpot.query.all()
        spot_ids = [spot.id for spot in spots]
        
        # 构建邻接表
        for spot_id in spot_ids:
            relations = PathRelation.query.filter_by(from_spot_id=spot_id).all()
            graph[spot_id] = []
            for rel in relations:
                graph[spot_id].append((rel.to_spot_id, rel.distance))
                
        return graph
    
    def dijkstra(self, start: int, end: int) -> Tuple[float, List[int]]:
        """
        Dijkstra算法计算最短路径
        :param start: 起点ID
        :param end: 终点ID
        :return: (最短距离, 路径节点列表)
        """
        # 初始化距离字典
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        
        # 优先队列
        heap = [(0, start)]
        
        # 前驱节点记录
        previous = {node: None for node in self.graph}
        
        while heap:
            current_dist, current_node = heapq.heappop(heap)
            
            # 如果到达终点
            if current_node == end:
                break
                
            # 遍历邻居
            for neighbor, weight in self.graph[current_node]:
                distance = current_dist + weight
                
                # 如果找到更短路径
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(heap, (distance, neighbor))
        
        # 构建路径
        path = []
        current = end
        
        if previous[current] is None and current != start:
            return (float('inf'), [])  # 不可达
            
        while current is not None:
            path.append(current)
            current = previous[current]
            
        path.reverse()
        
        return (distances[end], path)
    
    def get_shortest_path(self, start_id: int, end_id: int) -> Dict:
        """
        获取最短路径
        :param start_id: 起点ID
        :param end_id: 终点ID
        :return: 路径信息字典
        """
        distance, path = self.dijkstra(start_id, end_id)
        
        if distance == float('inf'):
            return {"error": "无法到达目的地"}
            
        # 获取路径详情
        path_details = []
        spots = {spot.id: spot for spot in ScenicSpot.query.all()}
        
        for i in range(len(path)-1):
            from_id = path[i]
            to_id = path[i+1]
            
            relation = PathRelation.query.filter_by(
                from_spot_id=from_id, 
                to_spot_id=to_id
            ).first()
            
            if relation:
                path_details.append({
                    "from": spots[from_id].name,
                    "to": spots[to_id].name,
                    "distance": relation.distance,
                    "time": relation.time,
                    "path_points": relation.path_points
                })
        
        return {
            "total_distance": distance,
            "path": path_details,
            "spots": [spots[node_id].name for node_id in path]
        }