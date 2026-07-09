# src/main.py
import argparse
import logging
import os
import sys
from pathlib import Path
import yaml

from src.cache import load_cache, save_cache
from src.fetcher import fetch_featured_deals
from src.parser import extract_all_deals
from src.filter import filter_high_value_deals
from src.reporter import display_cli, generate_html_report
from src.database import upload_deals_to_supabase

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = BASE_DIR / "config" / "config.yaml"

def setup_logging(level_str: str, log_file: str) -> None:
    level = getattr(logging, level_str.upper(), logging.INFO)
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    logs_dir = BASE_DIR / "logs"
    if not logs_dir.exists():
        logs_dir.mkdir(parents=True, exist_ok=True)
        
    log_path = logs_dir / Path(log_file).name
    
    logging.root.handlers = []
    handlers = [
        logging.FileHandler(log_path, encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
    logging.basicConfig(level=level, format=log_format, handlers=handlers)

def load_config_file(config_path: Path) -> dict:
    if not config_path.exists():
        print(f"ERROR: Configuration file '{config_path}' not found.", file=sys.stderr)
        sys.exit(1)
        
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"ERROR: Failed to parse YAML config file: {e}", file=sys.stderr)
        sys.exit(1)

def main() -> None:
    parser = argparse.ArgumentParser(description="Steam Deals Scanner command line utility tool engine.")
    parser.add_argument(
        "--config", 
        type=str, 
        default=str(DEFAULT_CONFIG_PATH),
        help="Path to an alternative custom config.yaml configuration asset."
    )
    parser.add_argument(
        "--min-discount",
        type=int,
        help="Override minimum discount percentage criteria threshold (0-100)."
    )
    parser.add_argument(
        "--max-price",
        type=float,
        help="Override maximum price ceiling allowed for matching records."
    )
    parser.add_argument(
        "--no-free",
        action="store_true",
        help="Disable free-to-play entries and target paid discounted items exclusively."
    )
    args = parser.parse_args()

    config_path = Path(args.config)
    config = load_config_file(config_path)
    
    log_cfg = config.get("logging", {})
    api_cfg = config.get("steam_api", {})
    output_cfg = config.get("output", {})
    scanner_cfg = config.get("scanner", {})
    
    setup_logging(
        level_str=log_cfg.get("level", "INFO"),
        log_file=log_cfg.get("file", "scanner.log")
    )
    logger = logging.getLogger("src.main")
    logger.info("Starting Steam Deals Scanner v1.2.0 engine orchestration...")

    cache_file = output_cfg.get("cache_file", "steam_deals_cache.json")
    refresh_interval = scanner_cfg.get("refresh_interval_seconds", 300)
    
    raw_data = load_cache(cache_file, refresh_interval)
    
    if raw_data is None:
        url = api_cfg.get("featured_url", "https://steampowered.com")
        raw_data = fetch_featured_deals(
            url=url,
            timeout_seconds=api_cfg.get("timeout_seconds", 10),
            max_retries=api_cfg.get("max_retries", 3)
        )
        
        if raw_data:
            save_cache(cache_file, raw_data)
        else:
            raw_data = load_cache(cache_file, refresh_interval=99999999)
            if not raw_data:
                logger.critical("No valid tracking data available from API instances or local file cache. Exiting.")
                sys.exit(1)

    app_details_template = api_cfg.get("app_details_url")
    all_games = extract_all_deals(raw_data, url_template=app_details_template)

    min_discount = args.min_discount if args.min_discount is not None else scanner_cfg.get("min_discount_percent", 80)
    max_price = args.max_price if args.max_price is not None else scanner_cfg.get("max_price_threshold", 40.0)
    include_free = False if args.no_free else scanner_cfg.get("include_free_to_play", True)
    max_results = scanner_cfg.get("max_results", 100)
    mega_deal_threshold = scanner_cfg.get("highlight_mega_deal", 90)
    
    filtered_deals = filter_high_value_deals(
        games=all_games,
        min_discount=scanner_cfg.get("min_discount_percent", 80),
        max_price=scanner_cfg.get("max_price_threshold", 40.0),
        include_free=scanner_cfg.get("include_free_to_play", True),
        mega_deal_threshold=scanner_cfg.get("highlight_mega_deal", 90),
        max_results=scanner_cfg.get("max_results", 100)
    )

    if output_cfg.get("cli_display", True):
        display_cli(filtered_deals)
        
    html_report_name = output_cfg.get("html_report", "deal_report.html")
    generate_html_report(filtered_deals, html_report_name)
    
    # Reads cloud parameters safely from system environment parameters
    supabase_url = os.environ.get("SUPABASE_URL")
    supabase_key = os.environ.get("SUPABASE_KEY")
    
    if supabase_url and supabase_key:
        upload_deals_to_supabase(filtered_deals, supabase_url, supabase_key)
    else:
        logger.info("Supabase credentials not found in environment variables. Database sync skipped.")
    
    logger.info("System execution framework finished successfully.")

if __name__ == "__main__":
    main()
