# tests/test_scanner.py
import pytest
from unittest.mock import patch, mock_open
import json
from pathlib import Path

from src.parser import normalize_game_item
from src.filter import filter_high_value_deals
from src.cache import load_cache, ensure_cache_dir
from src.reporter import ensure_reports_dir

@pytest.fixture
def raw_steam_game():
    return {
        "id": 730,
        "name": "Counter-Strike 2",
        "discounted": True,
        "discount_percent": 85,
        "original_price": 9990,
        "final_price": 1498
    }

@pytest.fixture
def mixed_games_list():
    return [
        {"app_id": 10, "name": "Cheap Deal", "discount_percent": 85, "final_price": 15.0},
        {"app_id": 20, "name": "Expensive Deal", "discount_percent": 80, "final_price": 55.0},
        {"app_id": 30, "name": "Low Discount Deal", "discount_percent": 40, "final_price": 12.0},
        {"app_id": 40, "name": "Free Game", "discount_percent": 100, "final_price": 0.0},
        {"app_id": 50, "name": "Mega Deal", "discount_percent": 95, "final_price": 5.0}
    ]

def test_normalize_game_item_converts_prices(raw_steam_game):
    test_template = "https://steampowered.com{ID}&fields=price_overview"
    
    result = normalize_game_item(raw_steam_game, url_template=test_template)
    
    assert result is not None
    assert result["app_id"] == 730
    assert result["original_price"] == 99.90
    assert result["final_price"] == 14.98
    assert result["url"] == "https://steampowered.com730&fields=price_overview"

def test_normalize_game_item_handles_invalid_data():
    broken_item = {"name": "Invalid Game", "discounted": True}
    assert normalize_game_item(broken_item) is None

def test_filter_high_value_deals_respects_price_threshold(mixed_games_list):
    results = filter_high_value_deals(
        mixed_games_list, 
        min_discount=80, 
        max_price=40.0, 
        include_free=True
    )
    
    game_names = [game["name"] for game in results]
    assert "Expensive Deal" not in game_names
    assert "Cheap Deal" in game_names

def test_filter_high_value_deals_toggles_free_to_play(mixed_games_list):
    results = filter_high_value_deals(
        mixed_games_list, 
        min_discount=80, 
        max_price=100.0, 
        include_free=False
    )
    
    game_names = [game["name"] for game in results]
    assert "Free Game" not in game_names

def test_filter_high_value_deals_identifies_mega_deals(mixed_games_list):
    results = filter_high_value_deals(
        mixed_games_list, 
        min_discount=80, 
        max_price=100.0, 
        include_free=True,
        mega_deal_threshold=90
    )
    
    mega_deal = next(game for game in results if game["name"] == "Mega Deal")
    cheap_deal = next(game for game in results if game["name"] == "Cheap Deal")
    
    assert mega_deal["is_mega_deal"] is True
    assert cheap_deal["is_mega_deal"] is False

@patch("src.cache.open", new_callable=mock_open)
@patch("src.cache.Path.exists")
def test_load_cache_returns_none_if_expired(mock_exists, mock_file):
    mock_exists.return_value = True
    
    expired_payload = json.dumps({
        "timestamp": 0,
        "data": {"games": []}
    })
    mock_file.return_value.read.return_value = expired_payload
    
    result = load_cache("dummy_cache.json", refresh_interval=300)
    assert result is None

@patch("src.cache.Path.mkdir")
@patch("src.cache.Path.exists")
def test_ensure_cache_dir_creates_folder_if_missing(mock_exists, mock_mkdir):
    mock_exists.return_value = False
    ensure_cache_dir()
    mock_mkdir.assert_called_once_with(parents=True, exist_ok=True)

@patch("src.reporter.Path.mkdir")
@patch("src.reporter.Path.exists")
def test_ensure_reports_dir_creates_folder_if_missing(mock_exists, mock_mkdir):
    mock_exists.return_value = False
    ensure_reports_dir()
    mock_mkdir.assert_called_once_with(parents=True, exist_ok=True)
