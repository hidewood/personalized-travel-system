"""
User-based collaborative filtering recommendation system
Aligned with Java version's UserBasedCF
"""
from typing import Dict, List, Tuple, Any
import math

class UserBasedCF:
    """User-based collaborative filtering recommendation system"""
    
    def __init__(self, data: Dict[int, Dict[int, int]]):
        """
        Initialize the recommendation system
        
        Args:
            data: Dictionary mapping user IDs to dictionaries mapping item IDs to ratings
        """
        self.data = data
    
    def similarity(self, user1: int, user2: int) -> float:
        """
        Calculate similarity between two users
        
        Args:
            user1: First user ID
            user2: Second user ID
            
        Returns:
            Similarity score between 0 and 1
        """
        # Get items rated by both users
        if user1 not in self.data or user2 not in self.data:
            return 0
        
        user1_items = set(self.data[user1].keys())
        user2_items = set(self.data[user2].keys())
        common_items = user1_items.intersection(user2_items)
        
        if not common_items:
            return 0
        
        # Calculate sum of squares of rating differences
        sum_of_squares = 0
        for item in common_items:
            sum_of_squares += (self.data[user1][item] - self.data[user2][item]) ** 2
        
        # Return similarity score
        return 1 / (1 + sum_of_squares)
    
    def recommend(self, target_user: int) -> List[Tuple[int, float]]:
        """
        Recommend items for a user
        
        Args:
            target_user: User ID to recommend items for
            
        Returns:
            List of tuples containing item ID and score, sorted by score
        """
        if target_user not in self.data:
            return []
        
        # Dictionary mapping item IDs to scores
        scores = {}
        
        # Calculate scores for each item
        for user in self.data:
            # Skip target user
            if user == target_user:
                continue
            
            # Calculate similarity between target user and this user
            similarity_score = self.similarity(target_user, user)
            
            # Skip users with no similarity
            if similarity_score == 0:
                continue
            
            # For each item rated by this user
            for item, rating in self.data[user].items():
                # Skip items already rated by target user
                if item in self.data[target_user] and self.data[target_user][item] > 0:
                    continue
                
                # Add weighted rating to score
                if item not in scores:
                    scores[item] = 0
                scores[item] += similarity_score * rating
        
        # Sort items by score
        sorted_scores = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return sorted_scores
