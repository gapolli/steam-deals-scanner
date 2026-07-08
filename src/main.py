# src/main.py
import argparse
import logging
import sys
from pathlib import Path
import yaml

# Importações dos módulos internos desenvolvidos nas fases anteriores
from src.cache import load_cache, save_cache
from src.fetcher import fetch_featured_deals
from src.parser import extract_all_deals
from src.filter import filter_high_value_deals
from src.reporter import display_cli, generate_html_report

# Descobre o diretório base do projeto para resolver caminhos relativos de forma segura
BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = BASE_DIR / "config" / "config.yaml"

def setup_logging(level_str: str, log_file: str):
    """Configura o sistema de logs da aplicação."""
    # Garante o nível correto do log baseado na string de configuração
    level = getattr(logging, level_str.upper(), logging.INFO)
    
    # Define o formato de exibição das mensagens
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Limpa handlers anteriores para evitar duplicidade de mensagens
    logging.root.handlers = []
    
    # Cria os gerenciadores de saída (Arquivo local + Console)
    handlers = [
        logging.FileHandler(BASE_DIR / log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
    
    logging.basicConfig(level=level, format=log_format, handlers=handlers)

def load_config_file(config_path: Path) -> dict:
    """Carrega as configurações estruturadas a partir de um arquivo YAML."""
    if not config_path.exists():
        print(f"ERRO: Arquivo de configuração '{config_path}' não encontrado.", file=sys.stderr)
        print("Certifique-se de que o arquivo config/config.yaml existe.", file=sys.stderr)
        sys.exit(1)
        
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"ERRO: Falha ao ler o arquivo YAML: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    """Função principal que orquestra o ciclo de vida do scanner."""
    # Configuração dos argumentos que podem ser recebidos via terminal
    parser = argparse.ArgumentParser(description="Steam Deals Scanner - Rastreamento inteligente de super promoções.")
    parser.add_argument(
        "--config", 
        type=str, 
        default=str(DEFAULT_CONFIG_PATH),
        help="Caminho personalizado para um arquivo config.yaml alternativo."
    )
    args = parser.parse_args()

    # 1. Carregamento de Configurações
    config_path = Path(args.config)
    config = load_config_file(config_path)
    
    # Isolamento das chaves do arquivo de configuração para variáveis locais
    log_cfg = config.get("logging", {})
    api_cfg = config.get("steam_api", {})
    output_cfg = config.get("output", {})
    scanner_cfg = config.get("scanner", {})
    
    # 2. Inicialização dos Logs
    setup_logging(
        level_str=log_cfg.get("level", "INFO"),
        log_file=log_cfg.get("file", "scanner.log")
    )
    logger = logging.getLogger("src.main")
    logger.info("Iniciando o Steam Deals Scanner v1.0.0...")

    # Extração de variáveis de cache e parâmetros operacionais
    cache_file = output_cfg.get("cache_file", "steam_deals_cache.json")
    refresh_interval = scanner_cfg.get("refresh_interval_seconds", 300)
    
    # 3. Verificação do Cache Local (Offline-First)
    raw_data = load_cache(cache_file, refresh_interval)
    
    # 4. Busca de Dados da API (Fallback se o cache não existir ou estiver expirado)
    if raw_data is None:
        logger.info("Cache local ausente ou expirado. Buscando dados novos na API da Steam...")
        url = api_cfg.get("featured_url", "https://steampowered.com")
        
        raw_data = fetch_featured_deals(
            url=url,
            timeout_seconds=api_cfg.get("timeout_seconds", 10),
            max_retries=api_cfg.get("max_retries", 3)
        )
        
        # Salva os novos dados baixados no cache se a requisição web foi bem-sucedida
        if raw_data:
            save_cache(cache_file, raw_data)
        else:
            logger.warning("Falha ao contatar a API da Steam. Tentando carregar cache expirado como fallback...")
            # Força o carregamento do cache mesmo antigo para que o app não pare de funcionar
            raw_data = load_cache(cache_file, refresh_interval=99999999)
            
            if not raw_data:
                logger.critical("Nenhum dado disponível na API e nenhum cache local encontrado. Encerrando.")
                sys.exit(1)

    # 5. Parsing e Extração da Lista de Jogos
    app_details_template = api_cfg.get("app_details_url")
    all_games = extract_all_deals(raw_data, url_template=app_details_template)
        
    # 6. Aplicação dos Filtros de Negócio
    min_discount = scanner_cfg.get("min_discount_percent", 80)
    max_results = scanner_cfg.get("max_results", 100)
    
    filtered_deals = filter_high_value_deals(
        games=all_games,
        min_discount=min_discount,
        max_results=max_results
    )

    # 7. Renderização e Emissão de Relatórios de Saída
    if output_cfg.get("cli_display", True):
        display_cli(filtered_deals)
        
    html_report_name = output_cfg.get("html_report", "deal_report.html")
    generate_html_report(filtered_deals, BASE_DIR / html_report_name)
    
    logger.info("Execução concluída com sucesso.")

if __name__ == "__main__":
    main()
