"""
Models package initialization
Import all models here for easy access
"""
# Import models
from .user import User
from .location import Location
from .location_browse_count import LocationBrowseCount
from .article import Article, ArticleScore
<<<<<<< HEAD
from .article_media import ArticleMedia
from .path_planning import Vertex, Edge
=======
from .path_planning import Vertex, Edge, Vertex2, Edge2
>>>>>>> 5ddebbd0ec12a20d087715841d2bed4a71e36967
from .location_favorite import LocationFavorite
from .restaurant import Restaurant

# Export all models
__all__ = [
    'User',
    'Location',
    'LocationBrowseCount',
    'Article',
    'ArticleScore',
    'ArticleMedia',
    'Vertex',
    'Edge',
    'Vertex2',
    'Edge2',
    'LocationFavorite',
    'Restaurant'
]
