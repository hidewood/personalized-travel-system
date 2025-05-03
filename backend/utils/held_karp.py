"""
Held-Karp algorithm for solving the Traveling Salesman Problem
Aligned with Java version's HeldKarp
"""
from typing import List, Dict, Tuple

def held_karp(distance_matrix: List[List[int]]) -> List[int]:
    """
    Held-Karp algorithm for solving the Traveling Salesman Problem

    Args:
        distance_matrix: Matrix of distances between vertices

    Returns:
        Optimal path as a list of vertex indices
    """
    n = len(distance_matrix)

    # 处理特殊情况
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

    # Create 2D arrays for dynamic programming
    # dp[mask][i] = minimum distance to visit all vertices in mask and end at vertex i
    dp = {}

    # parent[mask][i] = vertex visited before i in the optimal path to mask ending at i
    parent = {}

    # Initialize
    for i in range(n):
        dp[(1 << i, i)] = distance_matrix[0][i]
        parent[(1 << i, i)] = 0

    # Iterate over all possible subsets of vertices
    for mask in range(1, 1 << n):
        for end in range(n):
            # If end is not in the subset, skip
            if (mask & (1 << end)) == 0:
                continue

            # If the subset only contains end, we've already initialized it
            if mask == (1 << end):
                continue

            # Try all possible vertices before end
            dp[(mask, end)] = float('inf')
            for prev in range(n):
                # If prev is not in the subset or prev is end, skip
                if (mask & (1 << prev)) == 0 or prev == end:
                    continue

                # Calculate new distance
                new_dist = dp[(mask ^ (1 << end), prev)] + distance_matrix[prev][end]

                # Update if better
                if new_dist < dp.get((mask, end), float('inf')):
                    dp[(mask, end)] = new_dist
                    parent[(mask, end)] = prev

    # Find the optimal path
    mask = (1 << n) - 1
    end = 0
    min_dist = float('inf')

    # Find the best end vertex
    for i in range(1, n):
        # 不考虑从最后一个顶点回到第一个顶点的距离
        if dp.get((mask, i), float('inf')) < min_dist:
            min_dist = dp.get((mask, i), float('inf'))
            end = i

    # Reconstruct the path
    path = [0]  # Start with vertex 0
    while mask > 0:
        path.append(end)
        new_end = parent.get((mask, end))
        mask ^= (1 << end)
        end = new_end

    # Reverse the path to get the correct order
    path.reverse()

    return path
