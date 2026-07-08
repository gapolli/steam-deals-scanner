# Steam Deals Scanner
## Especificação Técnica do Projeto v1.0

---

## 1. Visão Geral

| Campo          | Valor                               |
|----------------|-------------------------------------|
| Nome do Projeto| Steam Deals Scanner                 |
| Descrição      | Monitorar promoções ≥80% e jogos grátis na Steam |
| Estado         | Planejamento (Pronto para desenvolvimento) |
| Duração Estimada| 6-8 horas (MVP)                    |
| Stack Tecnológica| Python 3.9+                        |
| Licença        | MIT                                 |

---

## 2. Objetivo

Monitorar automaticamente as APIs públicas da Steam para identificar:
- Jogos gratuitos por tempo limitado
- Jogos com desconto ≥80%
- Ofertas exclusivas e destaque

E notificar ao usuário via interface web/CLI + exportação HTML.

---

## 3. Escopo - Funcionalidades Inclusas (MVP)

| ID | Funcionalidade                          | Prioridade |
|----|----------------------------------------|------------|
| F01| Fetch de featured deals da Steam       | P0         |
| F02| Parsing de JSON para extrair app_id, nome, desconto | P0 |
| F03| Filtro por % de desconto configurável (default 80%) | P0 |
| F04| Exibição em terminal (lista formatada) | P0         |
| F05| Cache local em JSON (offline)          | P1         |
| F06| Relatório HTML exportável              | P1         |
| F07| Links diretos para páginas da Steam    | P0         |
| F08| Timestamp de cada deal (quando foi capturado) | P1 |

---

## 4. Escopo - Funcionalidades Exclusas (Fase 2+)

| ID | Funcionalidade              | Justificativa              |
|----|----------------------------|----------------------------|
| E01| Web scraping alternativo    | API atual funcional        |
| E02| Integração Telegram/Discord | Complexidade fora scope    |
| E03| Autenticação Steam          | Não necessária             |
| E04| Histórico persistente em DB | Cache JSON suficiente      |
| E05| Monitoramento contínuo (daemon) | Execução manual OK     |
---

## 5. Arquitetura

Componentes Principais:

1. fetcher.py: Chamadas HTTP para Steam API
2. parser.py: Transformação JSON -> objetos Python
3. filter.py: Lógica de filtro por desconto
4. cache.py: Persistência local simples
5. reporter.py: Geração HTML/CLI output

Diagrama de Fluxo:

[Start] -> [Config Load]
    -> [Fetch Featured API]
    -> {Success?} -> [Yes: Parse JSON]
                 -> [No: Load Cache]
    -> {Has Cache?} -> [Yes: Parse]
                   -> [No: Display Empty]
    -> [Filter >= 80% Discount]
    -> [Save New Cache]
    -> [Display CLI Output]
    -> [Generate HTML Report]
    -> [End]

---

## 6. Endpoints Steam Utilizados

| Endpoint    | URL                                                    | Uso                                      |
|-------------|--------------------------------------------------------|------------------------------------------|
| Featured    | https://store.steampowered.com/api/featured/?cc=br     | Lista de promoções destacadas regionais  |
| AppDetails  | https://store.steampowered.com/api/appdetails?appids={ID}&fields=price_overview | Preços individuais por app |

Estrutura de Dados Esperada (Featured):

{
  "large_capsules": [
    {
      "id": 730,
      "name": "Counter-Strike 2",
      "discounted": true,
      "discount_percent": 85,
      "original_price": 999,
      "final_price": 149,
      "header_image": "https://cdn.akamai.steamstatic.com/..."
    }
  ],
  "exclusive_deals": [],
  "small_capsules": []
}

---

## 7. Especificações Técnicas - Stack Tecnológico

| Camada          | Tecnologia       | Versão   |
|-----------------|------------------|----------|
| Linguagem       | Python           | 3.9+     |
| HTTP Client     | requests         | 2.31.0   |
| Serialização    | built-in json    | 3.x      |
| Data Time       | built-in datetime| 3.x      |
| Template HTML   | Jinja2 (opcional)| 3.1+     |

Requisitos do Sistema:

- CPU: 1 core
- RAM: 256MB
- Disk: 50MB
- Network: HTTP(S) outbound
- OS: Linux/macOS/Windows

Dependências Externas:

| Dependency        | Purpose                    | Criticality |
|-------------------|----------------------------|-------------|
| Steam API (public)| Fonte primária de dados    | P0          |
| Python 3.9+       | Runtime                    | P0          |
| requests library  | HTTP client                | P0          |
---

## 8. Fluxo de Execução

1. Inicio -> Carregar configuracao
2. Buscar Featured API da Steam
3. API respondeu com sucesso? 
   - Sim: Parsear JSON dos dados recebidos
   - Nao: Tentar carregar cache local
4. Cache existe?
   - Sim: Usar dados do cache
   - Nao: Exibir mensagem de erro
5. Filtrar jogos com desconto >= 80%
6. Salvar novo cache em disco
7. Exibir resultados no terminal
8. Gerar relatorio HTML opcional
9. Encerrar

---

## 9. Tratamento de Erros

| Cenario                    | Acao                          | Log Level  |
|----------------------------|-------------------------------|------------|
| API unavailable            | Fallback para cache local     | WARNING    |
| JSON malformado            | Ignorar item, continuar       | ERROR      |
| app_id invalido            | Silencioso skip               | DEBUG      |
| Sem conexao internet       | Usar cache + aviso ao usuario | INFO       |
| Rate limit detectado       | Esperar 60s, retry automatico | WARNING    |

---

## 10. Cronograma de Desenvolvimento

| Fase | Tarefa                       | Est.  | Status |
|------|------------------------------|-------|--------|
| 1    | Setup ambiente + deps        | 0.5h  | Box    |
| 2    | Fetch + parser Steam API     | 2h    | Box    |
| 3    | Sistema de filtro            | 0.5h  | Box    |
| 4    | Cache local (JSON)           | 1h    | Box    |
| 5    | Output CLI formatado         | 0.5h  | Box    |
| 6    | Gerador de relatorio HTML    | 1h    | Box    |
| 7    | Testes manuais + debug       | 1h    | Box    |
| 8    | README + docs minimas        | 0.5h  | Box    |
| TOTAL|                              | 7h    |        |

---

## 11. Riscos e Mitigacoes

| Risco                       | Prob.  | Impacto | Mitigacao                    |
|-----------------------------|--------|---------|------------------------------|
| Steam API muda endpoint     | Baixa  | Critico | Logging + alerta de mudanca  |
| Rate limiting por IP        | Media  | Alto    | Delay entre requests (5s)    |
| Dados incompletos/parciais  | Baixa  | Medio   | Mostrar warning, exibir parcial|
| Caracteres UTF-8 quebrados  | Baixa  | Baixo   | Encoding explicito utf-8     |
| API offline temporariamente | Media  | Alto    | Cache + fallback automatico  |

---

## 12. Critérios de Sucesso

| Criterio          | Metrica                    | Status Atual  |
|-------------------|----------------------------|---------------|
| Conectividade     | API responde em <5s        | Validado      |
| Parsing           | >95% items extraídos certo | Pendente      |
| Desempenho        | <2s para 100 apps          | Pendente      |
| Cache             | Persistencia funcional     | Pendente      |
| UX                | Usuario entende resultados | Pendente      |

---

## 13. Decisões de Design

| Decisao              | Alternativa Rejeitada | Razao                                    |
|----------------------|----------------------|------------------------------------------|
| Python 3.9+          | Node.js              | Bibliotecas mais maduras para parsing    |
| requests lib         | httpx/aiohttp        | Synchronous OK para MVP                  |
| JSON cache           | SQLite               | Menor complexidade para ~100 registros   |
| HTML estatico        | Flask web server     | Deploy zero-config                       |
| CLI-first            | Web-only             | Desenvolvimento mais rapido              |

---

## 14. Glossário

| Termo          | Definicao                                           |
|----------------|-----------------------------------------------------|
| AppID          | Identificador numerico unico na Steam               |
| Capsule        | Cartao visual de jogo na featured page              |
| Featured Deals | End-point Steam com promocoes em destaque           |
| Discount Percent| Porcentagem de desconto (0-100)                    |

---

## 15. Referências

- Steam Store API Docs: https://wiki.teamfortress.com/wiki/WebAPI
- SteamDB API: https://steamlpc.github.io/steamdb-api/
- API testada: https://store.steampowered.com/api/featured/?cc=br

---

## 16. Histórico de Versões

| Versao | Data        | Autor          | Mudancas             |
|--------|-------------|----------------|----------------------|
| 1.0    | 08 Jul 2026 | Desenvolvedor  | Especificacao inicial|
