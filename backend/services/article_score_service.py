"""
Article score service
Aligned with Java version's ArticleScoreServiceImpl
"""
from typing import Dict, Any, List
from models.article import Article, ArticleScore
from utils.database import db

class ArticleScoreService:
    """Article score service class"""
    
    def __init__(self):
        """Initialize the service"""
        pass
    
    def get_average_score(self, article_id: int) -> float:
        """
        Get average score for an article
        
        Args:
            article_id: Article ID
            
        Returns:
            Average score
        """
        try:
            # Get all scores for this article
            scores = ArticleScore.query.filter_by(article_id=article_id).all()
            
            if not scores:
                return 0.0
            
            # Calculate average
            total = sum(score.score for score in scores)
            return total / len(scores)
        except Exception as e:
            print(f"Error getting average score: {e}")
            return 0.0
    
    def set_score(self, user_id: int, article_id: int, score: float) -> bool:
        """
        Set score for an article
        
        Args:
            user_id: User ID
            article_id: Article ID
            score: Score value
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Check if article exists
            article = Article.query.get(article_id)
            if not article:
                return False
            
            # Check if user has already scored this article
            existing_score = ArticleScore.query.filter_by(
                user_id=user_id, article_id=article_id).first()
            
            if existing_score:
                # Update existing score
                existing_score.score = score
            else:
                # Create new score
                new_score = ArticleScore(
                    user_id=user_id,
                    article_id=article_id,
                    score=score
                )
                db.session.add(new_score)
            
            # Update article evaluation
            article.evaluation = self.get_average_score(article_id)
            
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(f"Error setting score: {e}")
            return False
