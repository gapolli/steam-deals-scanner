# src/cache.py
import json
import logging
import time
from pathlib import Path

logger = logging.getLogger(__name__)

# Define o diretório de cache padrão relativo à raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = BASE_DIR / "cache"

def ensure_cache_dir():
    """Garante que a pasta cache/ exista no sistema de arquivos."""
    if not CACHE_DIR.exists():
        try:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            logger.debug(f"Diretório de cache criado com sucesso: {CACHE_DIR}")
        except Exception as e:
            logger.error(f"Falha ao criar diretório de cache '{CACHE_DIR}': {e}")

def get_cache_path(filename: str) -> Path:
    """Retorna o caminho absoluto completo para o arquivo de cache."""
    ensure_cache_dir()
    return CACHE_DIR / filename

def save_cache(filename: str, data: dict) -> bool:
    """
    Salva um dicionário Python em um arquivo JSON local adicionando um timestamp.
    Retorna True se salvo com sucesso, False caso contrário.
    """
    cache_path = get_cache_path(filename)
    payload = {
        "timestamp": time.time(),
        "data": data
    }
    try:
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
        logger.info(f"Dados salvos com sucesso no cache: cache/{filename}")
        return True
    except Exception as e:
        logger.error(f"Erro ao salvar dados no arquivo de cache {cache_path}: {e}")
        return False

def load_cache(filename: str, refresh_interval: int) -> dict | None:
    """
    Carrega os dados do arquivo JSON local se ele for válido e não tiver expirado.
    
    :param filename: Nome do arquivo de cache.
    :param refresh_interval: Tempo de expiração do cache em segundos.
    :return: Dicionário com os dados salvos ou None se o cache estiver expirado/inválido.
    """
    cache_path = get_cache_path(filename)
    
    if not cache_path.exists():
        logger.debug(f"Arquivo de cache cache/{filename} não encontrado.")
        return None
        
    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            payload = json.load(f)
            
        cached_time = payload.get("timestamp", 0)
        current_time = time.time()
        
        # Verifica se o intervalo de tempo atual ultrapassou o limite configurado
        if current_time - cached_time > refresh_interval:
            logger.info(f"O cache local cache/{filename} expirou.")
            return None
            
        logger.info(f"Usando dados válidos carregados do cache local: cache/{filename}")
        return payload.get("data")
        
    except json.JSONDecodeError:
        logger.warning(f"Arquivo de cache cache/{filename} corrompido ou malformado.")
        return None
    except Exception as e:
        logger.error(f"Erro inesperado ao ler o arquivo de cache: {e}")
        return None
