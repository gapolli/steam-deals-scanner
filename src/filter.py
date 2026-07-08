# src/filter.py
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def filter_high_value_deals(games: List[Dict[str, Any]], min_discount: int = 80, max_results: int = 100) -> List[Dict[str, Any]]:
    """
    Filtra a lista de jogos mantendo apenas aqueles que cumprem os requisitos mínimos
    de desconto ou que são totalmente gratuitos.
    
    :param games: Lista de jogos normalizados.
    :param min_discount: Porcentagem mínima de desconto aceita (0-100).
    :param max_results: Limite máximo de registros no retorno.
    :return: Lista filtrada e ordenada do maior desconto para o menor.
    """
    filtered_deals = []
    
    for game in games:
        discount = game.get("discount_percent", 0)
        
        # Condição de captura: Desconto maior/igual ao configurado OU jogo 100% grátis
        if discount >= min_discount or game.get("final_price") == 0.0:
            filtered_deals.append(game)
            
    # Ordenação decrescente baseada na porcentagem de desconto (Maiores ofertas primeiro)
    filtered_deals.sort(key=lambda x: x.get("discount_percent", 0), reverse=True)
    
    # Limita o tamanho do resultado final com base na configuração do projeto
    limited_deals = filtered_deals[:max_results]
    
    logger.info(f"Filtro aplicado (Desconto >= {min_discount}%). Selecionados {len(limited_deals)} de {len(filtered_deals)} elegíveis.")
    return limited_deals
