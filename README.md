# Steam Deals Scanner

Monitor automatizado de promocoes na Steam com desconto >=80% ou jogos gratis.

## Recursos

- Monitore promocoes: Verifica automaticamente as APIs publicas da Steam
- Filtro inteligente: Mostra apenas jogos com >=80% de desconto ou gratis
- Cache offline: Resultados salvos localmente para consulta sem internet
- Multiplos formatos: Saida no terminal, JSON e relatorio HTML
- Zero dependencias complexas: Funciona apenas com Python e bibliotecas padrao

## Instalacao

### Pre-requisitos

- Python 3.9+
- pip (gerenciador de pacotes Python)

### Passo a passo

Clone o repositório:
git clone https://github.com/SEU_USUARIO/steam-deals-scanner.git
cd steam-deals-scanner

Crie ambiente virtual (opcional mas recomendado):
python -m venv venv

Ative o ambiente:
Windows: venv\Scripts\activate
Linux/Mac: source venv/bin/activate

Instale as dependências:
pip install -r requirements.txt

(Opcional) Configure parâmetros em config/config.yaml

## Uso Basico

Executar o scanner:
python src/main.py

Com configuracoes personalizadas:
python src/main.py --config=config/custom_config.yaml

### Exemplo de saida

```text
============================================================
JOGOS EM PROMOCAO (< 20% do preco original)
============================================================
Data: 2024-07-08 14:32
Total encontrado: 3
------------------------------------------------------------

1. Counter-Strike 2
   Desconto: 85% OFF
   Preco original: R$ 99,90
   Preco atual: R$ 14,99
   Link: https://store.steampowered.com/app/730
```

## Estrutura do Projeto

```text
steam-deals-scanner/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── fetcher.py           # Chamadas API Steam
│   ├── parser.py            # Parsing JSON
│   ├── filter.py            # Filtros de desconto
│   ├── cache.py             # Persistencia local
│   └── reporter.py          # Geracao de relatorios
├── config/
│   └── config.yaml          # Configuracoes padrao
├── docs/
│   └── api_docs.md          # Documentacao da API
├── tests/
│   └── test_fetcher.py      # Testes unitarios (futuro)
├── requirements.txt         # Dependencias
├── .gitignore
└── README.md
```

## Configuracao

Edite config/config.yaml para personalizar:

scanner:
  min_discount_percent: 80    # Minimo desconto para aparecer
  max_results: 100           # Maximo de resultados
  refresh_interval_seconds: 300  # Atualizacao a cada 5min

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

## Desenvolvimento

Rodando testes:
python -m pytest tests/

Contribuicao:
1. Fork o projeto
2. Crie uma branch (git checkout -b feature/AmazingFeature)
3. Commit suas mudancas (git commit -m 'Add some AmazingFeature')
4. Push para a branch (git push origin feature/AmazingFeature)
5. Abra um Pull Request

## Licenca

Distribuido sob licenca MIT. Veja LICENSE para mais informacoes.

## Contato

Desenvolvido por @gapolli - veja perfil no GitHub

Ultima atualizacao: 08 Jul 2026