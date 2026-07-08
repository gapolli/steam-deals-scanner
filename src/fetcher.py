# src/fetcher.py
import logging
import time
import requests
from typing import Optional

logger = logging.getLogger(__name__)

def fetch_featured_deals(url: str, timeout_seconds: int = 10, max_retries: int = 3) -> Optional[dict]:
    """
    Realiza uma requisição HTTP GET para obter as ofertas em destaque da Steam.
    Implementa um mecanismo de retry com espera exponencial caso ocorram falhas temporárias.
    
    :param url: URL do endpoint público da Steam.
    :param timeout_seconds: Tempo máximo de espera para resposta do servidor.
    :param max_retries: Quantidade máxima de tentativas em caso de falha de rede.
    :return: Dicionário JSON decodificado ou None se a requisição falhar totalmente.
    """
    headers = {
        "User-Agent": "SteamDealsScanner/1.0.0 (CLI Tool; Gaming Community Project)"
    }
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Iniciando requisição para a API da Steam (Tentativa {attempt + 1}/{max_retries})...")
            response = requests.get(url, headers=headers, timeout=timeout_seconds)
            
            # Tratamento explícito para proteção contra Rate Limiting (Too Many Requests)
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 60))
                logger.warning(f"Rate limiting detectado (HTTP 429). Aguardando {retry_after}s antes de tentar novamente.")
                time.sleep(retry_after)
                continue
                
            # Dispara uma exceção para outros status codes de erro (4xx, 5xx)
            response.raise_for_status()
            
            try:
                data = response.json()
                logger.debug("Dados recebidos da API decodificados com sucesso para JSON.")
                return data
            except ValueError as json_err:
                logger.error(f"Resposta recebida não é um JSON válido: {json_err}")
                logger.debug(f"Início do payload bruto recebido: {response.text[:500]}")
                return None
                
        except requests.exceptions.Timeout:
            logger.warning(f"Timeout de conexão atingido após {timeout_seconds} segundos.")
            
        except requests.exceptions.SSLError as ssl_err:
            logger.error(f"Erro de verificação de certificado SSL: {ssl_err}")
            logger.warning("Dica: Atualize os certificados ca-certificates do seu sistema operacional.")
            
        except requests.exceptions.RequestException as req_err:
            logger.error(f"Falha de comunicação na API da Steam: {req_err}")
            
        # Cálculo de Backoff Exponencial para a próxima tentativa (2s, 4s, etc.)
        if attempt < max_retries - 1:
            sleep_time = 2 ** attempt
            logger.info(f"Aguardando {sleep_time} segundos para tentar uma nova conexão...")
            time.sleep(sleep_time)
            
    logger.error("Todas as tentativas de contato com a API da Steam falharam.")
    return None
