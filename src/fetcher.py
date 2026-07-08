# src/fetcher.py
import logging
import time
import requests
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

def fetch_featured_deals(url: str, timeout_seconds: int = 10, max_retries: int = 3) -> Optional[Dict[str, Any]]:
    headers = {
        "User-Agent": "SteamDealsScanner/1.1.0 (CLI Tool; Gaming Community Project)"
    }
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Querying Steam Store API endpoint (Attempt {attempt + 1}/{max_retries})...")
            response = requests.get(url, headers=headers, timeout=timeout_seconds)
            
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 60))
                logger.warning(f"Rate limit triggered (HTTP 429). Backing off for {retry_after}s.")
                time.sleep(retry_after)
                continue
                
            response.raise_for_status()
            
            try:
                return response.json()
            except ValueError as json_err:
                logger.error(f"Received response payload is not a valid JSON structure: {json_err}")
                return None
                
        except requests.exceptions.Timeout:
            logger.warning(f"Network timeout reached after waiting {timeout_seconds} seconds.")
            
        except requests.exceptions.SSLError as ssl_err:
            logger.error(f"SSL certificate validation state failure: {ssl_err}")
            
        except requests.exceptions.RequestException as req_err:
            logger.error(f"Outbound network communication failure with Steam storefronts: {req_err}")
            
        if attempt < max_retries - 1:
            sleep_time = 2 ** attempt
            logger.info(f"Waiting {sleep_time} seconds before executing next reconnection attempt...")
            time.sleep(sleep_time)
            
    logger.error("All scheduled validation requests to the Steam API instances failed.")
    return None
