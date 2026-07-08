# src/reporter.py
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

def ensure_reports_dir() -> None:
    if not REPORTS_DIR.exists():
        try:
            REPORTS_DIR.mkdir(parents=True, exist_ok=True)
            logger.debug(f"Reports directory successfully created at: {REPORTS_DIR}")
        except Exception as e:
            logger.error(f"Failed to create reports directory '{REPORTS_DIR}': {e}")

def display_cli(deals: List[Dict[str, Any]]) -> None:
    print("\n" + "=" * 60)
    print("STEAM DISCOUNTS AND DEALS")
    print("=" * 60)
    print(f"Scan Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total deals found: {len(deals)}")
    print("-" * 60)
    
    if not deals:
        print("No deals found matching the current criteria.")
        print("-" * 60)
        return

    for index, game in enumerate(deals, start=1):
        price_orig = f"R$ {game['original_price']:.2f}" if game['original_price'] is not None else "N/A"
        price_final = f"R$ {game['final_price']:.2f}" if game['final_price'] > 0 else "FREE!"
        
        mega_tag = " [🔥 MEGA DEAL!]" if game.get("is_mega_deal") else ""
        
        print(f"{index}. {game['name']}{mega_tag}")
        print(f"   Discount: {game['discount_percent']}% OFF")
        print(f"   Original: {price_orig} -> Current: {price_final}")
        print(f"   Store Link: {game['url']}")
        print("-" * 60)

def generate_html_report(deals: List[Dict[str, Any]], output_filename: str) -> None:
    ensure_reports_dir()
    report_path = REPORTS_DIR / output_filename
    now_str = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    
    table_rows = ""
    for index, game in enumerate(deals, start=1):
        p_orig = f"R$ {game['original_price']:.2f}" if game['original_price'] is not None else "N/A"
        p_final = f"R$ {game['final_price']:.2f}" if game['final_price'] > 0 else "FREE"
        
        if game.get("is_mega_deal"):
            badge_class = "badge-mega"
            badge_text = f"{game['discount_percent']}% OFF 🔥"
        elif game['discount_percent'] == 100:
            badge_class = "badge-free"
            badge_text = "FREE"
        else:
            badge_class = "badge-discount"
            badge_text = f"{game['discount_percent']}% OFF"
        
        table_rows += f"""
        <tr>
            <td>{index}</td>
            <td><strong>{game['name']}</strong></td>
            <td><span class="badge {badge_class}">{badge_text}</span></td>
            <td class="price-old">{p_orig}</td>
            <td class="price-current">{p_final}</td>
            <td><a href="{game['url']}" target="_blank" class="btn-link">View Store ➔</a></td>
        </tr>
        """

    if not deals:
        table_rows = "<tr><td colspan='6' style='text-align:center;'>No high value deals found at the moment.</td></tr>"

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Steam Deals Report</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #1b2838; color: #c7d5e0; margin: 0; padding: 20px; }}
        .container {{ max-width: 1000px; margin: 0 auto; background-color: #171a21; padding: 30px; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.5); }}
        h1 {{ color: #66c0f4; margin-top: 0; border-bottom: 2px solid #2a475e; padding-bottom: 10px; }}
        .meta {{ color: #8f98a0; font-size: 0.9em; margin-bottom: 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #2a475e; }}
        th {{ background-color: #2a475e; color: #fff; }}
        tr:hover {{ background-color: #242934; }}
        .badge {{ padding: 5px 10px; border-radius: 4px; font-weight: bold; font-size: 0.85em; }}
        .badge-discount {{ background-color: #4c6b22; color: #a4d007; }}
        .badge-free {{ background-color: #2f68b1; color: #ffffff; }}
        .badge-mega {{ background-color: #b13737; color: #ffffff; }}
        .price-old {{ text-decoration: line-through; color: #8f98a0; }}
        .price-current {{ font-weight: bold; color: #a4d007; font-size: 1.1em; }}
        .btn-link {{ background-color: #214b6b; color: #66c0f4; text-decoration: none; padding: 6px 12px; border-radius: 4px; font-size: 0.9em; transition: 0.2s; }}
        .btn-link:hover {{ background-color: #66c0f4; color: #171a21; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Steam Deals Dashboard</h1>
        <div class="meta">Last scan: {now_str}</div>
        <table>
            <thead>
                <tr>
                    <th style="width: 5%">#</th>
                    <th style="width: 45%">Game Title</th>
                    <th style="width: 15%">Discount</th>
                    <th style="width: 12%">Base Price</th>
                    <th style="width: 13%">Current Price</th>
                    <th style="width: 10%">Action</th>
                </tr>
            </thead>
            <tbody>
                {table_rows}
            </tbody>
        </table>
    </div>
</body>
</html>
"""
    try:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        logger.info(f"HTML report successfully generated at reports/{output_filename}")
    except Exception as e:
        logger.error(f"Failed to write HTML report to {report_path}: {e}")
