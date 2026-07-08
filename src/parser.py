# src/parser.py
import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

def safe_get(data: Any, key_path: str, default: Any = None) -> Any:
    result = data
    for key in key_path.split('.'):
        if isinstance(result, dict):
            result = result.get(key, default)
        else:
            return default
    return result

def normalize_game_item(item: Dict[str, Any], url_template: str = None) -> Optional[Dict[str, Any]]:
    app_id = item.get("id")
    name = item.get("name")
    
    if app_id is None or not name:
        return None
        
    is_discounted = item.get("discounted", False)
    discount_percent = item.get("discount_percent", 0)
    original_price = item.get("original_price")
    final_price = item.get("final_price")
    
    if original_price is not None:
        original_price = float(original_price) / 100.0
    if final_price is not None:
        final_price = float(final_price) / 100.0
        
    if item.get("final_price") == 0 or discount_percent == 100:
        is_discounted = True
        discount_percent = 100
        original_price = original_price or 0.0
        final_price = 0.0

    if not url_template:
        url_template = "https://steampowered.com{ID}&fields=price_overview"
    
    game_url = url_template.replace("{ID}", str(app_id))

    return {
        "app_id": int(app_id),
        "name": str(name),
        "is_discounted": bool(is_discounted),
        "discount_percent": int(discount_percent),
        "original_price": original_price,
        "final_price": final_price,
        "url": game_url
    }

def extract_all_deals(raw_json: Dict[str, Any], url_template: str = None) -> List[Dict[str, Any]]:
    normalized_games = []
    seen_ids = set()
    
    target_sections = [
        "large_capsules", 
        "exclusive_deals", 
        "small_capsules", 
        "featured_win", 
        "featured_mac", 
        "featured_linux"
    ]
    
    for section in target_sections:
        items_list = raw_json.get(section, [])
        if not isinstance(items_list, list):
            continue
            
        for item in items_list:
            normalized = normalize_game_item(item, url_template=url_template)
            if normalized:
                game_id = normalized["app_id"]
                if game_id not in seen_ids:
                    seen_ids.add(game_id)
                    normalized_games.append(normalized)
                    
    logger.info(f"Extraction complete. Mapped {len(normalized_games)} unique items cleanly.")
    return normalized_games
