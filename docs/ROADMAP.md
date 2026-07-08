# Roadmap - Steam Deals Scanner

Plano de progresso do projeto até o ponto atual e próximos passos.

---

## Visao Geral

| Item | Status |
|------|--------|
| Nome do Projeto | Steam Deals Scanner |
| Versao Atual | 1.0.0 |
| Data de Inicio | 08 Jul 2026 |
| Status Atual | Em desenvolvimento - Configuracao e Codigos base completos |
| Próximos Passos | Testes, Git, Publicacao |

---

## Progresso Atual

### Fase 1: Planejamento e Documentacao - CONCLUÍDA

| Tarefa | Status | Observacao |
|--------|--------|------------|
| Especificacao Tecnica (SPEC.md) | Completo | Ambos os projetos documentados |
| README.md | Completo | Instrucoes de uso e instalacao |
| TROUBLESHOOTING.md | Completo | Guia de resolucao de problemas |
| ROADMAP.md | Em progreso | Este documento |

### Fase 2: Estrutura do Projeto - CONCLUÍDA

| Arquivo/Diretorio | Status | Observacao |
|-------------------|--------|------------|
| steam-deals-scanner/ (diretorio raiz) | Criado | Pasta principal do projeto |
| src/ | Criado | Pasta para codigos fontes |
| config/ | Criado | Pasta para configuracoes |
| docs/ | Criado | Pasta para documentacao |
| tests/ | Criado | Pasta para testes (vazio por enquanto) |
| .gitignore | Criado | Exclui padroes Python |
| requirements.txt | Criado | Dependencias (requests) |
| config/config.yaml | Criado | Configuracoes do scanner |

### Fase 3: Codigos Fonte - CONCLUÍDA

| Arquivo | Status | Observacao |
|---------|--------|------------|
| src/__init__.py | Completo | Package initialization |
| src/main.py | Completo | Entry point principal |
| src/fetcher.py | Completo | Chamadas API Steam |
| src/parser.py | Completo | Processamento JSON |
| src/cache.py | Completo | Persistencia local |
| src/reporter.py | Completo | Exibicao e relatorios |
| Correcäo de Imports | Concluido | module fix aplicado |

### Fase 4: Testes Iniciais - PARCIAL

| Teste | Status | Observacao |
|-------|--------|------------|
| venv criado | Concluido | Ambiente virtual ativado |
| Dependencias instaladas | Pendente | pip install -r requirements.txt |
| Teste de importacao | Pendente | python quick_test.py |
| Execucao main.py | Pendente | python src/main.py |
| Verificacao de arquivos gerados | Pendente | cache e HTML |

### Fase 5: Git e Publicacao - PENDENTE

| Tarefa | Status |
|--------|--------|
| Arquivo LICENSE | Nao criado |
| Commit inicial | Nao feito |
| Remote repository | Nao configurado |
| Push para GitHub | Nao feito |
| Configuracao GitHub Wiki | Nao iniciada |

---

## Cronograma de Conclusao

### O que Foi Feito (Ja Concluido)

| Data | Item |
|------|------|
| 08 Jul 2026 | SPEC.md Steam Deals |
| 08 Jul 2026 | Spec.md BusDemand |
| 08 Jul 2026 | Estrutura de diretorio |
| 08 Jul 2026 | README.md |
| 08 Jul 2026 | .gitignore |
| 08 Jul 2026 | requirements.txt |
| 08 Jul 2026 | config/config.yaml |
| 08 Jul 2026 | src/__init__.py |
| 08 Jul 2026 | src/main.py |
| 08 Jul 2026 | src/fetcher.py |
| 08 Jul 2026 | src/parser.py |
| 08 Jul 2026 | src/cache.py |
| 08 Jul 2026 | src/reporter.py |
| 08 Jul 2026 | Correcäo de ModuleNotFoundError |
| 08 Jul 2026 | TROUBLESHOOTING.md |

### Proximos Passos Imediatos (Hoje)

| Ordem | Tarefa | Status | Est. |
|-------|--------|--------|------|
| 1 | Instalar dependencia | Pendente | 5min |
| 2 | Testar importacoes | Pendente | 5min |
| 3 | Executar main.py | Pendente | 10min |
| 4 | Verificar arquivos gerados | Pendente | 5min |
| 5 | Criar arquivo LICENSE | Pendente | 5min |
| 6 | Commit inicial Git | Pendente | 10min |
| 7 | Push para GitHub | Pendente | 10min |
| **Total** | | | **50min** |

### Futuro (Fase 2+)

| Item | Prioridade | Descricao |
|------|------------|-----------|
| Implementar teste de verdade | P1 | Teste com API Steam real |
| Adicionar PyYAML | P2 | Para ler config.yaml real |
| GitHub Wiki | P2 | Documentacao interativa |
| Releases no GitHub | P2 | Tags para versoes |
| README com badges | P3 | Shields.io status |
| Testes unitarios | P1 | pytest suite |
| Continuous Integration | P2 | GitHub Actions |
| Dockerfile | P3 | Containerizacao |

---

## Metricas de Progresso

| Metrica | Valor | Meta |
|---------|-------|------|
| Arquivos criados | 15 | 15 |
| Linhas de codigo | ~400 | ~600 |
| Documentacao completa | 3 docs | 3 docs |
| Testes funcionando | 0 | >= 5 |
| Cobertura de teste | 0% | >= 70% |
| Build CI | Nao configurado | Configurado |

---

## Checklist Final para Publicacao

### Pre-Publicacao

- [ ] venv ativado e configurado
- [ ] Dependencias instaladas (pip list)
- [ ] main.py executa sem erros
- [ ] Arquivos de teste sao gerados (cache, HTML)
- [ ] LICENSE file criado
- [ ] Todos os arquivos .py sem erros de sintaxe
- [ ] README.md com instrucoes corretas

### Post-Publicacao

- [ ] Repositorio GitHub criado publico
- [ ] First commit hecho
- [ ] Remote configurado (origin)
- [ ] Push bem-sucedido
- [ ] Wiki iniciada
- [ ] Issues template criado
- [ ] Contributing guidelines adicionados

---

## Comandos de Validacao Final

Validacao de Ambiente:

python --version
pip list
which python
ls -la
tree -L 3

Validacao de Codigos:

python -c "from src.fetcher import fetch_featured_deals"
python src/main.py --help
python src/fetcher.py
python src/parser.py

Validacao de Git:

git status
git init
git add .
git commit -m "Initial commit: Steam Deals Scanner v1.0.0"

---

## Riscos Conhecidos

| Risco | Impacto | Mitigacao |
|-------|---------|-----------|
| API Steam offline | Alto | Cache com fallback |
| Mudanca na API Steam | Medio | Logs + alerta versao |
| Rate limiting | Medio | Delay entre requests |
| Erros de encoding | Baixo | UTF-8 explicito |
| Permissao de arquivo | Baixo | chmod u+w |

---

## Decisoes Tecnicas

| Decisao | Alternativa | Justificativa |
|---------|-------------|---------------|
| Imports simples | imports do pacote | Simplificacao para venv |
| Python 3.9+ | Node.js/Go | Familiaridade + bibliotecas |
| requests lib | httpx/aiohttp | Simplicitade para MVP |
| Cache JSON | SQLite | Menor complexidade |
| CLI primeiro | Web app | Desenvolvimento mais rapido |
| config.yaml | .properties | Hierarquia + tipos nativos |

---

## Contato e Suporte

| Canal | Uso |
|-------|-----|
| Issues GitHub | Bugs e funcionalidades |
| Discussoes GitHub | Perguntas e suporte |
| Email (autor) | Contato direto |

---

## Historico

| Data | Versao | Mudancas | Autor |
|------|--------|----------|-------|
| 08 Jul 2026 | 1.0 | Versao inicial deste roadmap | Desenvolvedor |

---

Ultima atualizacao: 08 Jul 2026