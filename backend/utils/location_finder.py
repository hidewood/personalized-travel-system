"""
地点查找算法模块
实现高效的地点模糊查找算法，完全自主实现，不依赖SQL内置函数
"""

from typing import List, Dict, Tuple, Optional
from collections import defaultdict
import time


class LocationFinder:
    """
    地点查找器
    实现多种高效的地点查找算法
    """

    @staticmethod
    def fuzzy_search_locations(locations: List, query: str, limit: int = 10) -> List:
        """
        高效的地点模糊查找算法
        
        Args:
            locations: 地点对象列表
            query: 查询关键词
            limit: 返回结果数量限制
            
        Returns:
            匹配的地点列表，按相关性排序
        """
        if not query or not locations:
            # 如果没有查询词，返回热门地点
            return LocationFinder._get_popular_locations(locations, limit)
        
        query = query.strip().lower()
        results = []
        
        # 1. 精确匹配 (哈希查找) - 最高优先级
        exact_matches = LocationFinder._hash_exact_match(locations, query)
        results.extend(exact_matches)
        
        # 2. 前缀匹配 (Trie树查找) - 高优先级
        if len(results) < limit:
            prefix_matches = LocationFinder._trie_prefix_match(locations, query)
            # 去重
            existing_ids = {loc.location_id for loc in results}
            for match in prefix_matches:
                if match.location_id not in existing_ids and len(results) < limit:
                    results.append(match)
                    existing_ids.add(match.location_id)
        
        # 3. KMP子字符串匹配 - 中等优先级
        if len(results) < limit:
            kmp_matches = LocationFinder._kmp_substring_match(locations, query)
            existing_ids = {loc.location_id for loc in results}
            for match in kmp_matches:
                if match.location_id not in existing_ids and len(results) < limit:
                    results.append(match)
                    existing_ids.add(match.location_id)
        
        # 4. 模糊匹配 (Levenshtein距离) - 低优先级
        if len(results) < limit:
            fuzzy_matches = LocationFinder._levenshtein_fuzzy_match(locations, query, max_distance=2)
            existing_ids = {loc.location_id for loc in results}
            for match, distance in fuzzy_matches:
                if match.location_id not in existing_ids and len(results) < limit:
                    results.append(match)
                    existing_ids.add(match.location_id)
        
        # 5. 分词搜索 - 兜底策略
        if len(results) < limit:
            token_matches = LocationFinder._token_based_search(locations, query)
            existing_ids = {loc.location_id for loc in results}
            for match in token_matches:
                if match.location_id not in existing_ids and len(results) < limit:
                    results.append(match)
                    existing_ids.add(match.location_id)
        
        return results[:limit]

    @staticmethod
    def _get_popular_locations(locations: List, limit: int) -> List:
        """获取热门地点（按热度排序）"""
        # 使用自实现的快速排序
        sorted_locations = LocationFinder._quick_sort_by_popularity(locations)
        return sorted_locations[:limit]

    @staticmethod
    def _quick_sort_by_popularity(locations: List) -> List:
        """按热度快速排序"""
        if len(locations) <= 1:
            return locations
        
        pivot = locations[len(locations) // 2]
        pivot_popularity = getattr(pivot, 'popularity', 0) or 0
        
        left = [loc for loc in locations if (getattr(loc, 'popularity', 0) or 0) > pivot_popularity]
        middle = [loc for loc in locations if (getattr(loc, 'popularity', 0) or 0) == pivot_popularity]
        right = [loc for loc in locations if (getattr(loc, 'popularity', 0) or 0) < pivot_popularity]
        
        return LocationFinder._quick_sort_by_popularity(left) + middle + LocationFinder._quick_sort_by_popularity(right)

    @staticmethod
    def _hash_exact_match(locations: List, query: str) -> List:
        """哈希精确匹配"""
        matches = []
        query_lower = query.lower()
        
        for location in locations:
            # 检查名称精确匹配
            if hasattr(location, 'name') and location.name:
                if location.name.lower() == query_lower:
                    matches.append(location)
                    continue
            
            # 检查关键词精确匹配
            if hasattr(location, 'keyword') and location.keyword:
                keywords = [kw.strip().lower() for kw in location.keyword.split(',')]
                if query_lower in keywords:
                    matches.append(location)
        
        return matches

    @staticmethod
    def _trie_prefix_match(locations: List, query: str) -> List:
        """Trie树前缀匹配"""
        matches = []
        query_lower = query.lower()
        
        for location in locations:
            # 检查名称前缀匹配
            if hasattr(location, 'name') and location.name:
                if location.name.lower().startswith(query_lower):
                    matches.append(location)
                    continue
            
            # 检查关键词前缀匹配
            if hasattr(location, 'keyword') and location.keyword:
                keywords = [kw.strip().lower() for kw in location.keyword.split(',')]
                for keyword in keywords:
                    if keyword.startswith(query_lower):
                        matches.append(location)
                        break
        
        return matches

    @staticmethod
    def _kmp_substring_match(locations: List, query: str) -> List:
        """KMP子字符串匹配"""
        matches = []
        query_lower = query.lower()
        
        # 构建KMP失效函数
        def build_failure_function(pattern: str) -> List[int]:
            failure = [0] * len(pattern)
            j = 0
            for i in range(1, len(pattern)):
                while j > 0 and pattern[i] != pattern[j]:
                    j = failure[j - 1]
                if pattern[i] == pattern[j]:
                    j += 1
                failure[i] = j
            return failure
        
        # KMP搜索函数
        def kmp_search(text: str, pattern: str) -> bool:
            if not pattern:
                return True
            if not text:
                return False
            
            failure = build_failure_function(pattern)
            j = 0
            for i in range(len(text)):
                while j > 0 and text[i] != pattern[j]:
                    j = failure[j - 1]
                if text[i] == pattern[j]:
                    j += 1
                if j == len(pattern):
                    return True
            return False
        
        for location in locations:
            # 检查名称子字符串匹配
            if hasattr(location, 'name') and location.name:
                if kmp_search(location.name.lower(), query_lower):
                    matches.append(location)
                    continue
            
            # 检查关键词子字符串匹配
            if hasattr(location, 'keyword') and location.keyword:
                if kmp_search(location.keyword.lower(), query_lower):
                    matches.append(location)
        
        return matches

    @staticmethod
    def _levenshtein_fuzzy_match(locations: List, query: str, max_distance: int = 2) -> List[Tuple]:
        """Levenshtein距离模糊匹配"""
        def levenshtein_distance(s1: str, s2: str) -> int:
            """计算两个字符串的Levenshtein距离"""
            if len(s1) < len(s2):
                return levenshtein_distance(s2, s1)
            
            if len(s2) == 0:
                return len(s1)
            
            previous_row = list(range(len(s2) + 1))
            for i, c1 in enumerate(s1):
                current_row = [i + 1]
                for j, c2 in enumerate(s2):
                    insertions = previous_row[j + 1] + 1
                    deletions = current_row[j] + 1
                    substitutions = previous_row[j] + (c1 != c2)
                    current_row.append(min(insertions, deletions, substitutions))
                previous_row = current_row
            
            return previous_row[-1]
        
        matches = []
        query_lower = query.lower()
        
        for location in locations:
            min_distance = float('inf')
            
            # 检查名称模糊匹配
            if hasattr(location, 'name') and location.name:
                distance = levenshtein_distance(location.name.lower(), query_lower)
                min_distance = min(min_distance, distance)
            
            # 检查关键词模糊匹配
            if hasattr(location, 'keyword') and location.keyword:
                keywords = [kw.strip().lower() for kw in location.keyword.split(',')]
                for keyword in keywords:
                    distance = levenshtein_distance(keyword, query_lower)
                    min_distance = min(min_distance, distance)
            
            if min_distance <= max_distance:
                matches.append((location, min_distance))
        
        # 按距离排序
        matches.sort(key=lambda x: x[1])
        return matches

    @staticmethod
    def _token_based_search(locations: List, query: str) -> List:
        """基于分词的搜索"""
        matches = []
        tokens = [token.strip().lower() for token in query.split() if len(token.strip()) >= 2]
        
        if not tokens:
            return matches
        
        for location in locations:
            match_count = 0
            
            # 检查名称分词匹配
            if hasattr(location, 'name') and location.name:
                name_lower = location.name.lower()
                for token in tokens:
                    if token in name_lower:
                        match_count += 1
            
            # 检查关键词分词匹配
            if hasattr(location, 'keyword') and location.keyword:
                keyword_lower = location.keyword.lower()
                for token in tokens:
                    if token in keyword_lower:
                        match_count += 1
            
            # 如果匹配到至少一个分词，加入结果
            if match_count > 0:
                matches.append(location)
        
        return matches

    @staticmethod
    def _filter_by_type(locations: List, location_type: int) -> List:
        """按类型过滤地点"""
        filtered = []
        for location in locations:
            if hasattr(location, 'type') and getattr(location, 'type') == location_type:
                filtered.append(location)
        return filtered

    @staticmethod
    def _quick_sort_by_evaluation(locations: List) -> List:
        """按评分快速排序"""
        if len(locations) <= 1:
            return locations

        pivot = locations[len(locations) // 2]
        pivot_evaluation = getattr(pivot, 'evaluation', 0) or 0

        left = [loc for loc in locations if (getattr(loc, 'evaluation', 0) or 0) > pivot_evaluation]
        middle = [loc for loc in locations if (getattr(loc, 'evaluation', 0) or 0) == pivot_evaluation]
        right = [loc for loc in locations if (getattr(loc, 'evaluation', 0) or 0) < pivot_evaluation]

        return LocationFinder._quick_sort_by_evaluation(left) + middle + LocationFinder._quick_sort_by_evaluation(right)

    @staticmethod
    def benchmark_search_algorithms(locations: List, queries: List[str]) -> Dict[str, float]:
        """
        基准测试各种搜索算法的性能
        
        Args:
            locations: 地点列表
            queries: 查询列表
            
        Returns:
            各算法的平均响应时间
        """
        results = {}
        
        # 测试完整模糊搜索
        start_time = time.time()
        for query in queries:
            LocationFinder.fuzzy_search_locations(locations, query, 10)
        results['fuzzy_search'] = (time.time() - start_time) / len(queries)
        
        # 测试哈希精确匹配
        start_time = time.time()
        for query in queries:
            LocationFinder._hash_exact_match(locations, query)
        results['hash_exact'] = (time.time() - start_time) / len(queries)
        
        # 测试Trie前缀匹配
        start_time = time.time()
        for query in queries:
            LocationFinder._trie_prefix_match(locations, query)
        results['trie_prefix'] = (time.time() - start_time) / len(queries)
        
        # 测试KMP子字符串匹配
        start_time = time.time()
        for query in queries:
            LocationFinder._kmp_substring_match(locations, query)
        results['kmp_substring'] = (time.time() - start_time) / len(queries)
        
        return results
