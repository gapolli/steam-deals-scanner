# src/reporter.py
import logging
from datetime import datetime
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def display_cli(deals: List[Dict[str, Any]]):
    """Exibe a lista de promoções formatada diretamente no terminal de comandos."""
    print("\n" + "=" * 60)
    print("JOGOS EM PROMOÇÃO (Grandes Descontos e Ofertas Steam)")
    print("=" * 60)
    print(f"Data da Consulta: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total de jogos encontrados: {len(deals)}")
    print("-" * 60)
    
    if not deals:
        print("Nenhuma oferta encontrada com os critérios atuais estabelecidos.")
        print("-" * 60)
        return

    for index, game in enumerate(deals, start=1):
        price_orig = f"R$ {game['original_price']:.2f}" if game['original_price'] is not None else "N/A"
        price_final = f"R$ {game['final_price']:.2f}" if game['final_price'] > 0 else "GRÁTIS!"
        
        print(f"{index}. {game['name']}")
        print(f"   Desconto: {game['discount_percent']}% OFF")
        print(f"   Preço Original: {price_orig} -> Preço Atual: {price_final}")
        print(f"   Link da Loja: {game['url']}")
        print("-" * 60)

def generate_html_report(deals: List[Dict[str, Any]], output_filename: str):
    """Gera um relatório HTML estático visualmente polido, limpo e moderno."""
    now_str = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    
    # Construção de linhas da tabela dinâmica via loops de strings para evitar dependências pesadas
    table_rows = ""
    for index, game in enumerate(deals, start=1):
        p_orig = f"R$ {game['original_price']:.2f}" if game['original_price'] is not None else "N/A"
        p_final = f"R$ {game['final_price']:.2f}" if game['final_price'] > 0 else "GRÁTIS"
        badge_class = "badge-free" if game['discount_percent'] == 100 else "badge-discount"
        
        table_rows += f"""
        <tr>
            <td>{index}</td>
            <td><strong>{game['name']}</strong></td>
            <td><span class="badge {badge_class}">{game['discount_percent']}% OFF</span></td>
            <td class="price-old">{p_orig}</td>
            <td class="price-current">{p_final}</td>
            <td><a href="{game['url']}" target="_blank" class="btn-link">Ver na Steam ➔</a></td>
        </tr>
        """

    if not deals:
        table_rows = "<tr><td colspan='6' style='text-align:center;'>Nenhuma super promoção encontrada no momento.</td></tr>"

    # Template HTML inline estruturado com CSS limpo e moderno embutido
    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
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
        .badge-free {{ background-color: #b13737; color: #ffffff; }}
        .price-old {{ text-decoration: line-through; color: #8f98a0; }}
        .price-current {{ font-weight: bold; color: #a4d007; font-size: 1.1em; }}
        .btn-link {{ background-color: #214b6b; color: #66c0f4; text-decoration: none; padding: 6px 12px; border-radius: 4px; font-size: 0.9em; transition: 0.2s; }}
        .btn-link:hover {{ background-color: #66c0f4; color: #171a21; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Steam Deals Scanner — Relatório de Ofertas</h1>
        <div class="meta">Atualizado em: {now_str} | Filtro Aplicado: Maiores Descontos</div>
        <table>
            <thead>
                <tr>
                    <th style="width: 5%">#</th>
                    <th style="width: 45%">Nome do Jogo</th>
                    <th style="width: 15%">Desconto</th>
                    <th style="width: 12%">Preço Base</th>
                    <th style="width: 13%">Preço Atual</th>
                    <th style="width: 10%">Ação</th>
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
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(html_content)
        logger.info(f"Relatório visual gerado com sucesso: {output_filename}")
    except Exception as e:
        logger.error(f"Falha ao salvar o arquivo de relatório HTML em {output_filename}: {e}")
