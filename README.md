# Steam Deals Scanner

Automated monitor for Steam promotions with discount >=80% or free games.

## Features

- **Automated Cloud Run**: Executes completely serverless once a day via GitHub Actions.
- **PostgreSQL Cloud Sync**: Transmits compiled high-value rows directly into a Supabase instance.
- **Multi-Channel Notifications**: Real-time broadcast orchestration to Telegram, Discord, and Slack channels via Make (Integromat).
- **Smart Filtering**: Evaluates games based on minimum discounts, maximum budget limits, and free switches.
- **Offline Cache**: Preserves local states dynamically under the `cache/` directory to avoid rate limits.
- **Multiple Formats**: Outputs directly to terminal, structured static HTML dashboards under `reports/`, and cloud targets.

## Installation

### Prerequisites

- Python 3.9+
- pip (Python package manager)

### Step-by-step Setup

Clone the repository:
```bash
git clone https://github.com/gapolli/steam-deals-scanner.git
cd steam-deals-scanner
```

Create a virtual environment (optional but recommended):
```bash
python -m venv venv
```

Activate the environment:
*   Windows: `venv\Scripts\activate`
*   Linux/Mac: `source venv/bin/activate`

Install the required dependencies:
```bash
pip install -r requirements.txt
```

(Optional) Configure parameters inside `config/config.yaml`

## Environment Variables Configuration

To enable cloud persistence syncing with your Supabase database, export these parameters into your active terminal shell session:

```bash
export SUPABASE_URL="YOUR_SUPABASE_URL"
export SUPABASE_KEY="YOUR_SUPABASE_ANON_KEY"
```

## Basic Usage

Run the scanner orchestrator:
```bash
python -m src.main
```

Run with custom configuration files:
```bash
python -m src.main --config=config/custom_config.yaml
```

Run the standalone database connectivity validation tool:
```bash
python -m tools.quick_db_test
```

### Output Example

```text
============================================================
STEAM DISCOUNTS AND DEALS
============================================================
Scan Date: 2026-07-08 14:32
Total deals found: 3
------------------------------------------------------------

1. Counter-Strike 2 [🔥 MEGA DEAL!]
   Discount: 85% OFF
   Original Price: R$ 99.90 -> Current Price: R$ 14.99
   Link: https://store.steampowered.com/app/730
```

## Project Structure

```text
steam-deals-scanner/
├── .github/
│   └── workflows/
│       └── scanner.yml        # GitHub Actions cronjob automation rule
├── cache/
│   └── steam_deals_cache.json # Isolated cache storage
├── config/
│   └── config.yaml            # Default configurations
├── docs/
│   ├── API_DOCS.md            # Steam storefront endpoint documentation
│   ├── SPEC.md                # Technical specifications
│   └── TROUBLESHOOTING.md     # Error resolution guide
├── logs/
│   └── scanner.log            # Isolated execution system log files
├── reports/
│   └── deal_report.html       # Isolated HTML reports
├── src/
│   ├── __init__.py
│   ├── cache.py               # Cache management
│   ├── database.py            # Supabase cloud persistence link
│   ├── fetcher.py             # Steam API network handler
│   ├── filter.py              # Business logic filters
│   ├── main.py                # Main orchestrator entry point
│   ├── parser.py              # JSON structural parsing
│   └── reporter.py            # CLI and HTML output generation
├── tests/
│   ├── __init__.py
│   ├── test_integration.py    # Configuration integration tests
│   └── test_scanner.py        # Expanded unit testing suite
├── tools/
│   └── quick_db_test.py       # Live connection smoke testing utility
├── .gitignore
├── LICENSE
└── requirements.txt
```

## Configuration

Edit `config/config.yaml` to customize performance parameters:

```yaml
scanner:
  min_discount_percent: 80       # Minimum discount required to display
  max_results: 100              # Maximum cap for returned records
  refresh_interval_seconds: 300 # Cache expiration window (5 minutes)
  max_price_threshold: 40.00     # Maximum price ceiling allowed in BRL
  include_free_to_play: true    # Show or hide zero-cost entries
  highlight_mega_deal: 90        # Minimum discount to trigger the mega tag

steam_api:
  featured_url: "https://store.steampowered.com/api/featured/?cc=br"
  app_details_url: "https://store.steampowered.com/api/appdetails?appids={ID}&fields=price_overview"

output:
  cache_file: "steam_deals_cache.json"
  html_report: "deal_report.html"
  cli_display: true

logging:
  level: "INFO"
  file: "scanner.log"
```

## Development

Running the expanded test suite:
```bash
python -m pytest
```

Contributing:
1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the MIT License. See `LICENSE` for more information.