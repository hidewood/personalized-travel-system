"""
Models package initialization
Import all models here for easy access
"""
# Import models
from .user import User
from .location import Location, LocationBrowseCount
from .article import Article, ArticleScore
from .path_planning import Vertex, Edge

# Export all models
__all__ = [
    'User',
    'Location',
    'LocationBrowseCount',
    'Article',
    'ArticleScore',
    'Vertex',
    'Edge'
]
