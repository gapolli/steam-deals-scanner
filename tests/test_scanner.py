# tests/test_scanner.py
import pytest
from unittest.mock import patch, mock_open
import json

# Importações dos módulos do nosso projeto
from src.parser import normalize_game_item, extract_all_deals
from src.filter import filter_high_value_deals
from src.cache import save_cache, load_cache

# --- FIXTURES (Dados simulados de teste) ---
@pytest.fixture
def raw_steam_game():
    """Simula um jogo vindo diretamente do payload bruto da Steam."""
    return {
        "id": 730,
        "name": "Counter-Strike 2",
        "discounted": True,
        "discount_percent": 85,
        "original_price": 9990,  # R$ 99,90 em centavos
        "final_price": 1498      # R$ 14,98 em centavos
    }

@pytest.fixture
def normalized_games_list():
    """Simula uma lista de jogos já processados pelo parser."""
    return [
        {"app_id": 10, "name": "Jogo Barato", "discount_percent": 85, "final_price": 15.0},
        {"app_id": 20, "name": "Jogo No Limite", "discount_percent": 80, "final_price": 20.0},
        {"app_id": 30, "name": "Jogo Desconto Baixo", "discount_percent": 40, "final_price": 45.0},
        {"app_id": 40, "name": "Jogo Grátis", "discount_percent": 100, "final_price": 0.0}
    ]


# --- TESTES DO PARSER ---
def test_normalize_game_item_converts_prices(raw_steam_game):
    """Garante que os preços em centavos da Steam viram floats legíveis."""
    # Definimos o template exatamente como ele é esperado no ambiente
    test_template = "https://steampowered.com{ID}&fields=price_overview"
    result = normalize_game_item(raw_steam_game, url_template=test_template)
    assert result is not None
    assert result["app_id"] == 730
    assert result["original_price"] == 99.90
    assert result["final_price"] == 14.98
    assert result["url"] == "https://steampowered.com730&fields=price_overview"

def test_normalize_game_item_handles_invalid_data():
    """Garante que o parser pula de forma segura dados corrompidos ou sem ID."""
    broken_item = {"name": "Jogo Sem ID", "discounted": True}
    assert normalize_game_item(broken_item) is None


# --- TESTES DO FILTRO (Regras de Negócio) ---
def test_filter_high_value_deals_applies_percentage(normalized_games_list):
    """Garante que o filtro mantém apenas jogos >= 80% ou grátis."""
    # Filtro de teste isolado simulando a regra de negócio padrão (80%)
    results = filter_high_value_deals(normalized_games_list, min_discount=80, max_results=10)
    
    # Devem passar: Jogo Barato (85%), Jogo No Limite (80%) e Jogo Grátis (100%)
    assert len(results) == 3
    
    # Garante que o "Jogo Desconto Baixo" (40%) foi descartado com sucesso
    names = [game["name"] for game in results]
    assert "Jogo Desconto Baixo" not in names

def test_filter_high_value_deals_respects_max_results(normalized_games_list):
    """Garante que o parâmetro max_results limita a saída corretamente."""
    results = filter_high_value_deals(normalized_games_list, min_discount=10, max_results=2)
    assert len(results) == 2


# --- TESTES DE INFRAESTRUTURA (Cache) ---
@patch("src.cache.open", new_callable=mock_open)
@patch("src.cache.Path.exists")
def test_load_cache_returns_none_if_expired(mock_exists, mock_file):
    """Garante que o sistema ignora o cache local se ele passou do tempo limite."""
    mock_exists.return_value = True
    
    # Simula um arquivo de cache antigo salvo há muito tempo (timestamp = 0)
    expired_payload = json.dumps({
        "timestamp": 0,
        "data": {"games": []}
    })
    mock_file.return_value.read.return_value = expired_payload
    
    # Tenta carregar exigindo que o cache tenha menos de 300 segundos
    result = load_cache("dummy_cache.json", refresh_interval=300)
    assert result is None
