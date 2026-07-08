# tests/test_integration.py
import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config" / "config.yaml"

def test_production_config_yaml_is_valid_and_has_required_keys():
    assert CONFIG_FILE.exists(), f"O arquivo de configuração não foi encontrado em: {CONFIG_FILE}"
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    assert isinstance(config, dict), "O arquivo config.yaml deve estruturar um dicionário."
    assert "scanner" in config, "Seção 'scanner' ausente no config.yaml"
    assert "steam_api" in config, "Seção 'steam_api' ausente no config.yaml"
    assert "output" in config, "Seção 'output' ausente no config.yaml"
    assert "logging" in config, "Seção 'logging' ausente no config.yaml"
    assert "min_discount_percent" in config["scanner"], "Falta 'min_discount_percent' em 'scanner'"
    assert isinstance(config["scanner"]["min_discount_percent"], int), "'min_discount_percent' deve ser um inteiro"
    assert "featured_url" in config["steam_api"], "Falta 'featured_url' em 'steam_api'"
    assert config["steam_api"]["featured_url"].startswith("http"), "'featured_url' deve ser uma URL válida"
    assert "cache_file" in config["output"], "Falta 'cache_file' em 'output'"
    assert "html_report" in config["output"], "Falta 'html_report' in 'output'"
