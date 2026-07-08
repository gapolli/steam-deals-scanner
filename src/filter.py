# src/filter.py
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def filter_high_value_deals(
    games: List[Dict[str, Any]],
    min_discount: int = 80,
    max_price: float = 40.0,
    include_free: bool = True,
    mega_deal_threshold: int = 90,
    max_results: int = 100
) -> List[Dict[str, Any]]:
    
    filtered_deals = []
    
    for game in games:
        discount = game.get("discount_percent", 0)
        final_price = game.get("final_price", 0.0)
        
        if final_price > max_price:
            continue
            
        if final_price == 0.0 and not include_free:
            continue
            
        is_eligible = discount >= min_discount or final_price == 0.0
        
        if is_eligible:
            game["is_mega_deal"] = discount >= mega_deal_threshold
            filtered_deals.append(game)
            
    filtered_deals.sort(key=lambda x: x.get("discount_percent", 0), reverse=True)
    return filtered_deals[:max_results]
