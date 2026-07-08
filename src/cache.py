# src/cache.py
import json
import logging
import time
from pathlib import Path
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = BASE_DIR / "cache"

def ensure_cache_dir() -> None:
    if not CACHE_DIR.exists():
        try:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            logger.debug(f"Cache directory successfully created at: {CACHE_DIR}")
        except Exception as e:
            logger.error(f"Failed to create cache directory '{CACHE_DIR}': {e}")

def get_cache_path(filename: str) -> Path:
    ensure_cache_dir()
    return CACHE_DIR / filename

def save_cache(filename: str, data: Dict[str, Any]) -> bool:
    cache_path = get_cache_path(filename)
    payload = {
        "timestamp": time.time(),
        "data": data
    }
    try:
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
        logger.info(f"Data successfully cached at: cache/{filename}")
        return True
    except Exception as e:
        logger.error(f"Failed to write cache data to {cache_path}: {e}")
        return False

def load_cache(filename: str, refresh_interval: int) -> Optional[Dict[str, Any]]:
    cache_path = get_cache_path(filename)
    
    if not cache_path.exists():
        logger.debug(f"Cache file cache/{filename} does not exist.")
        return None
        
    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            payload = json.load(f)
            
        cached_time = payload.get("timestamp", 0)
        current_time = time.time()
        
        if current_time - cached_time > refresh_interval:
            logger.info(f"Cache file cache/{filename} has expired.")
            return None
            
        logger.info(f"Loading valid matching data from local cache: cache/{filename}")
        return payload.get("data")
        
    except json.JSONDecodeError:
        logger.warning(f"Cache file cache/{filename} appears to be corrupted or malformed.")
        return None
    except Exception as e:
        logger.error(f"Unexpected error while reading cache ledger: {e}")
        return None
