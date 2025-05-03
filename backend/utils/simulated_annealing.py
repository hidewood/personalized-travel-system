"""
Simulated Annealing algorithm for solving the Traveling Salesman Problem
Aligned with Java version's SimulatedAnnealing
"""
import random
import math
from typing import List

def simulated_annealing(distance_matrix: List[List[int]]) -> List[int]:
    """
    Simulated Annealing algorithm for solving the Traveling Salesman Problem

    Args:
        distance_matrix: Matrix of distances between vertices

    Returns:
        Near-optimal path as a list of vertex indices
    """
    # 处理特殊情况
    n = len(distance_matrix)
    if n <= 1:
        return [0]
    if n == 2:
        return [0, 1]

    # 检查是否所有顶点都可达
    all_reachable = True
    for i in range(n):
        for j in range(n):
            if i != j and (distance_matrix[i][j] is None or distance_matrix[i][j] == float('inf')):
                all_reachable = False
                break

    # 如果不是所有顶点都可达，返回贪心解
    if not all_reachable:
        # 简单地按顺序访问所有顶点
        return list(range(n))

    # 确保距离矩阵中没有 None 值
    for i in range(n):
        for j in range(n):
            if distance_matrix[i][j] is None:
                distance_matrix[i][j] = float('inf')

    # Parameters
    initial_temperature = 1000.0
    cooling_rate = 0.99
    min_temperature = 1e-6

    # Initialize with a random solution (keeping the first vertex fixed)
    current_solution = list(range(n))
    random.shuffle(current_solution[1:])  # Keep vertex 0 as the first one

    # Calculate initial cost
    current_cost = calculate_total_distance(distance_matrix, current_solution)

    # Keep track of the best solution
    best_solution = current_solution.copy()
    best_cost = current_cost

    # Simulated annealing
    temperature = initial_temperature

    while temperature > min_temperature:
        # Generate a neighbor solution by swapping two cities (excluding the first one)
        neighbor = current_solution.copy()
        i = random.randint(1, n - 1)
        j = random.randint(1, n - 1)
        neighbor[i], neighbor[j] = neighbor[j], neighbor[i]

        # Calculate the cost of the neighbor
        neighbor_cost = calculate_total_distance(distance_matrix, neighbor)

        # Decide whether to accept the neighbor
        if acceptance_probability(current_cost, neighbor_cost, temperature) > random.random():
            current_solution = neighbor
            current_cost = neighbor_cost

            # Update the best solution if needed
            if current_cost < best_cost:
                best_solution = current_solution.copy()
                best_cost = current_cost

        # Cool down
        temperature *= cooling_rate

    return best_solution

def calculate_total_distance(distance_matrix: List[List[int]], path: List[int]) -> int:
    """
    Calculate the total distance of a path

    Args:
        distance_matrix: Matrix of distances between vertices
        path: List of vertex indices representing a path

    Returns:
        Total distance of the path
    """
    total_distance = 0
    n = len(path)

    # 处理特殊情况
    if n <= 1:
        return 0

    for i in range(n - 1):
        # 确保索引有效且距离不为 None
        if path[i] < len(distance_matrix) and path[i+1] < len(distance_matrix):
            dist = distance_matrix[path[i]][path[i + 1]]
            if dist is not None:
                total_distance += dist
            else:
                total_distance += float('inf')  # 如果距离为 None，使用无穷大

    # 不添加从最后一个顶点回到第一个顶点的距离
    # 这样可以避免在顶点之间没有直接连接时使用无穷大的距离

    return total_distance

def acceptance_probability(current_cost: int, new_cost: int, temperature: float) -> float:
    """
    Calculate the probability of accepting a worse solution

    Args:
        current_cost: Cost of the current solution
        new_cost: Cost of the new solution
        temperature: Current temperature

    Returns:
        Probability of accepting the new solution
    """
    if new_cost < current_cost:
        return 1.0

    return math.exp((current_cost - new_cost) / temperature)
