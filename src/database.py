# src/database.py
import logging
import requests
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def upload_deals_to_supabase(deals: List[Dict[str, Any]], supabase_url: str, supabase_key: str) -> bool:
    if not supabase_url or not supabase_key:
        logger.warning("Supabase credentials missing. Skipping database payload sync.")
        return False
        
    if not deals:
        logger.info("No deals available to upload to Supabase.")
        return True

    # Prepares the API payload to match Supabase database constraints safely
    payload = []
    for game in deals:
        payload.append({
            "app_id": game["app_id"],
            "name": game["name"],
            "discount_percent": game["discount_percent"],
            "original_price": game["original_price"],
            "final_price": game["final_price"],
            "url": game["url"],
            "is_mega_deal": game.get("is_mega_deal", False)
        })

    # REST API endpoints target table matching standard Supabase design conventions
    target_url = f"{supabase_url.rstrip('/')}/rest/v1/steam_deals"
    
    headers = {
        "apikey": supabase_key,
        "Authorization": f"Bearer {supabase_key}",
        "Content-Type": "application/json",
        "Prefer": "resolution=merge-duplicates"  # Automatically updates game if AppID already exists
    }

    try:
        logger.info(f"Syncing {len(payload)} processed entries with Supabase PostgreSQL cloud...")
        response = requests.post(target_url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        
        logger.info("Database synchronization completed successfully.")
        return True
        
    except requests.exceptions.RequestException as err:
        logger.error(f"Failed to transmit data payload to Supabase endpoint: {err}")
        return False
