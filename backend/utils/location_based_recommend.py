"""
Location-based recommendation system
Aligned with Java version's LocationBasedRecommend
"""
from typing import Dict, List, Any
from models.location import Location

def location_based_recommend(user_view_counts: Dict[int, int], locations: List[Location]) -> List[Location]:
    """
    Recommend locations based on user's viewing history
    
    Args:
        user_view_counts: Dictionary mapping location IDs to view counts
        locations: List of all locations
        
    Returns:
        List of recommended locations
    """
    recommendations = []
    
    # Group locations by type and keyword
    location_map = {}
    for location in locations:
        key = f"{location.type}-{location.keyword}"
        if key not in location_map:
            location_map[key] = []
        location_map[key].append(location)
    
    # Sort locations by view count
    sorted_locations = sorted(
        user_view_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    # Get recommendations based on most viewed locations
    num_recommendations = len(sorted_locations)
    for i in range(min(num_recommendations, 10)):  # Limit to 10 categories
        location_id = sorted_locations[i][0]
        
        # Find the location object
        location_obj = None
        for location in locations:
            if location.id == location_id:
                location_obj = location
                break
        
        if location_obj:
            # Get similar locations
            key = f"{location_obj.type}-{location_obj.keyword}"
            similar_locations = location_map.get(key, [])
            
            # Add similar locations to recommendations
            for similar_location in similar_locations:
                if similar_location.id != location_id and similar_location not in recommendations:
                    recommendations.append(similar_location)
                    
                    # Limit total recommendations to 10
                    if len(recommendations) >= 10:
                        return recommendations
    
    # If we don't have enough recommendations, add popular locations
    if len(recommendations) < 10:
        # Sort all locations by popularity
        popular_locations = sorted(
            locations,
            key=lambda x: x.popularity,
            reverse=True
        )
        
        # Add popular locations not already in recommendations
        for location in popular_locations:
            if location not in recommendations:
                recommendations.append(location)
                
                # Limit total recommendations to 10
                if len(recommendations) >= 10:
                    break
    
    return recommendations
