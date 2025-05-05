"""
Advanced recommendation system using efficient search and sort algorithms
"""
from typing import List, Dict, Tuple, Set, Any
import heapq
import math
from collections import defaultdict, Counter
from models.location import Location
from models.user import User
from models.location_browse import LocationBrowseHistory
from utils.database import db

class AdvancedRecommendationSystem:
    """
    Advanced recommendation system using efficient search and sort algorithms
    """
    
    def __init__(self):
        """Initialize the recommendation system"""
        # Cache for location data
        self.location_cache = {}
        # Cache for user browsing history
        self.user_browse_cache = {}
        # Cache for location similarity
        self.location_similarity_cache = {}
        # Cache for user similarity
        self.user_similarity_cache = {}
        # Cache expiration time (in seconds)
        self.cache_expiration = 3600
        # Last cache update time
        self.last_cache_update = 0
    
    def refresh_cache(self, force=False):
        """
        Refresh the cache if needed
        
        Args:
            force: Force refresh even if cache is not expired
        """
        import time
        current_time = time.time()
        
        # Check if cache is expired
        if not force and current_time - self.last_cache_update < self.cache_expiration:
            return
        
        # Update location cache
        locations = Location.query.all()
        self.location_cache = {location.location_id: location for location in locations}
        
        # Update last cache update time
        self.last_cache_update = current_time
    
    def get_user_browse_history(self, user_id: int) -> Dict[int, int]:
        """
        Get user's browsing history
        
        Args:
            user_id: User ID
            
        Returns:
            Dictionary mapping location IDs to browse counts
        """
        # Check if in cache
        if user_id in self.user_browse_cache:
            return self.user_browse_cache[user_id]
        
        # Query from database
        browse_history = LocationBrowseHistory.query.filter_by(user_id=user_id).all()
        
        # Count occurrences of each location
        browse_counts = defaultdict(int)
        for history in browse_history:
            browse_counts[history.location_id] += 1
        
        # Cache the result
        self.user_browse_cache[user_id] = dict(browse_counts)
        
        return self.user_browse_cache[user_id]
    
    def calculate_user_similarity(self, user1_id: int, user2_id: int) -> float:
        """
        Calculate similarity between two users using Jaccard similarity
        
        Args:
            user1_id: First user ID
            user2_id: Second user ID
            
        Returns:
            Similarity score between 0 and 1
        """
        # Check if in cache
        cache_key = (min(user1_id, user2_id), max(user1_id, user2_id))
        if cache_key in self.user_similarity_cache:
            return self.user_similarity_cache[cache_key]
        
        # Get browsing history
        user1_history = self.get_user_browse_history(user1_id)
        user2_history = self.get_user_browse_history(user2_id)
        
        # Get sets of locations
        user1_locations = set(user1_history.keys())
        user2_locations = set(user2_history.keys())
        
        # Calculate Jaccard similarity
        intersection = len(user1_locations.intersection(user2_locations))
        union = len(user1_locations.union(user2_locations))
        
        if union == 0:
            similarity = 0
        else:
            similarity = intersection / union
        
        # Cache the result
        self.user_similarity_cache[cache_key] = similarity
        
        return similarity
    
    def calculate_location_similarity(self, loc1_id: int, loc2_id: int) -> float:
        """
        Calculate similarity between two locations
        
        Args:
            loc1_id: First location ID
            loc2_id: Second location ID
            
        Returns:
            Similarity score between 0 and 1
        """
        # Check if in cache
        cache_key = (min(loc1_id, loc2_id), max(loc1_id, loc2_id))
        if cache_key in self.location_similarity_cache:
            return self.location_similarity_cache[cache_key]
        
        # Get locations
        loc1 = self.location_cache.get(loc1_id)
        loc2 = self.location_cache.get(loc2_id)
        
        if not loc1 or not loc2:
            return 0
        
        # Initialize similarity score
        similarity = 0
        
        # Type similarity (30%)
        if loc1.type == loc2.type:
            similarity += 0.3
        
        # Keyword similarity (70%)
        if loc1.keyword and loc2.keyword:
            # Split keywords
            loc1_keywords = set(k.strip() for k in loc1.keyword.split(','))
            loc2_keywords = set(k.strip() for k in loc2.keyword.split(','))
            
            # Calculate Jaccard similarity for keywords
            intersection = len(loc1_keywords.intersection(loc2_keywords))
            union = len(loc1_keywords.union(loc2_keywords))
            
            if union > 0:
                keyword_similarity = intersection / union
                similarity += 0.7 * keyword_similarity
        
        # Cache the result
        self.location_similarity_cache[cache_key] = similarity
        
        return similarity
    
    def find_similar_users(self, user_id: int, limit: int = 10) -> List[Tuple[int, float]]:
        """
        Find users similar to the given user using efficient search
        
        Args:
            user_id: User ID
            limit: Maximum number of similar users to return
            
        Returns:
            List of tuples containing user ID and similarity score, sorted by similarity
        """
        # Get all users
        users = User.query.filter(User.user_id != user_id).all()
        
        # Calculate similarity for each user
        similarities = []
        for user in users:
            similarity = self.calculate_user_similarity(user_id, user.user_id)
            if similarity > 0:  # Only consider users with some similarity
                similarities.append((user.user_id, similarity))
        
        # Use heap sort to get top similar users
        return heapq.nlargest(limit, similarities, key=lambda x: x[1])
    
    def collaborative_filtering(self, user_id: int, limit: int = 10) -> List[Tuple[int, float]]:
        """
        Recommend locations using collaborative filtering
        
        Args:
            user_id: User ID
            limit: Maximum number of recommendations
            
        Returns:
            List of tuples containing location ID and score, sorted by score
        """
        # Refresh cache if needed
        self.refresh_cache()
        
        # Get user's browsing history
        user_history = self.get_user_browse_history(user_id)
        user_locations = set(user_history.keys())
        
        # Find similar users
        similar_users = self.find_similar_users(user_id)
        
        if not similar_users:
            return []
        
        # Calculate scores for each location
        location_scores = defaultdict(float)
        
        for similar_user_id, similarity in similar_users:
            # Get similar user's browsing history
            similar_user_history = self.get_user_browse_history(similar_user_id)
            
            # For each location browsed by similar user
            for location_id, count in similar_user_history.items():
                # Skip locations already browsed by target user
                if location_id in user_locations:
                    continue
                
                # Add weighted score
                location_scores[location_id] += similarity * count
        
        # Use heap sort to get top recommendations
        top_locations = heapq.nlargest(limit, location_scores.items(), key=lambda x: x[1])
        
        return top_locations
    
    def content_based_filtering(self, user_id: int, limit: int = 10) -> List[Tuple[int, float]]:
        """
        Recommend locations using content-based filtering
        
        Args:
            user_id: User ID
            limit: Maximum number of recommendations
            
        Returns:
            List of tuples containing location ID and score, sorted by score
        """
        # Refresh cache if needed
        self.refresh_cache()
        
        # Get user's browsing history
        user_history = self.get_user_browse_history(user_id)
        
        if not user_history:
            return []
        
        # Get user's browsed locations
        user_locations = set(user_history.keys())
        
        # Get all locations not browsed by user
        candidate_locations = set(self.location_cache.keys()) - user_locations
        
        # Calculate keyword frequency from user's browsed locations
        keyword_counter = Counter()
        type_counter = Counter()
        
        for loc_id in user_locations:
            location = self.location_cache.get(loc_id)
            if location:
                # Count location type
                type_counter[location.type] += 1
                
                # Count keywords
                if location.keyword:
                    for keyword in location.keyword.split(','):
                        keyword_counter[keyword.strip()] += 1
        
        # Get most common keywords and types
        top_keywords = [k for k, _ in keyword_counter.most_common(5)]
        top_types = [t for t, _ in type_counter.most_common(3)]
        
        # Calculate scores for candidate locations
        location_scores = {}
        
        for loc_id in candidate_locations:
            location = self.location_cache.get(loc_id)
            if not location:
                continue
            
            score = 0
            
            # Type matching (30%)
            if location.type in top_types:
                score += 0.3 * (type_counter[location.type] / sum(type_counter.values()))
            
            # Keyword matching (70%)
            if location.keyword:
                loc_keywords = [k.strip() for k in location.keyword.split(',')]
                matching_keywords = set(loc_keywords) & set(top_keywords)
                if top_keywords:
                    score += 0.7 * (len(matching_keywords) / len(top_keywords))
            
            location_scores[loc_id] = score
        
        # Use heap sort to get top recommendations
        top_locations = heapq.nlargest(limit, location_scores.items(), key=lambda x: x[1])
        
        return top_locations
    
    def hybrid_recommendation(self, user_id: int, limit: int = 10, 
                             weights: Dict[str, float] = None) -> List[Tuple[int, float]]:
        """
        Hybrid recommendation combining collaborative filtering, content-based filtering, and popularity
        
        Args:
            user_id: User ID
            limit: Maximum number of recommendations
            weights: Dictionary of weights for each component (collaborative, content, popularity)
            
        Returns:
            List of tuples containing location ID and score, sorted by score
        """
        # Set default weights if not provided
        if weights is None:
            weights = {
                'collaborative': 1.0,
                'content': 1.0,
                'popularity': 0.5
            }
        
        # Get recommendations from each method
        collaborative_recs = dict(self.collaborative_filtering(user_id, limit=limit*2))
        content_recs = dict(self.content_based_filtering(user_id, limit=limit*2))
        
        # Get all candidate locations
        candidate_locations = set(collaborative_recs.keys()) | set(content_recs.keys())
        
        # If no recommendations from collaborative or content filtering, use all locations
        if not candidate_locations:
            candidate_locations = set(self.location_cache.keys())
        
        # Calculate hybrid scores
        hybrid_scores = {}
        
        for loc_id in candidate_locations:
            location = self.location_cache.get(loc_id)
            if not location:
                continue
            
            # Initialize score components
            collaborative_score = collaborative_recs.get(loc_id, 0)
            content_score = content_recs.get(loc_id, 0)
            popularity_score = location.popularity / 100 if location.popularity else 0
            
            # Normalize scores
            max_collaborative = max(collaborative_recs.values()) if collaborative_recs else 1
            max_content = max(content_recs.values()) if content_recs else 1
            
            if max_collaborative > 0:
                collaborative_score /= max_collaborative
            if max_content > 0:
                content_score /= max_content
            
            # Calculate weighted score
            score = (
                weights['collaborative'] * collaborative_score +
                weights['content'] * content_score +
                weights['popularity'] * popularity_score
            )
            
            hybrid_scores[loc_id] = score
        
        # Use heap sort to get top recommendations
        top_locations = heapq.nlargest(limit, hybrid_scores.items(), key=lambda x: x[1])
        
        return top_locations
