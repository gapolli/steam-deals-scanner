# Troubleshooting - Steam Deals Scanner

Guia completo para resolver problemas comuns no projeto.

---

## Indice

1. Problemas de Ambiente
2. Problemas de Execucao
3. Problemas de Rede/Internet
4. Problemas de Permissao
5. Problemas de Arquivo
6. Problemas da API Steam
7. Debug Avancado
8. Ferramentas de Diagnostico

---

## 1. Problemas de Ambiente

### 1.1 ModuleNotFoundError: No module named 'src'

Sintoma:
ModuleNotFoundError: No module named 'src'

Causa: Python nao reconhece src como pacote quando executado diretamente.

Soluciones:

Opcao A - Corrigir imports:
Em src/main.py, mudar:
from src.fetcher import ...
from src.parser import ...

Para:
from fetcher import ...
from parser import ...

Opcao B - Usar module flag:
cd ..
python -m src.main

Opcao C - Adicionar ao PYTHONPATH:
export PYTHONPATH="${PYTHONPATH:+${PYTHONPATH}:}$(pwd)"
python src/main.py

---

### 1.2 Virtual Environment Nao Ativa

Sintoma:
(venv) nao aparece no prompt ou comandos pip instalam globalmente.

Diagnostico:
Verificar se venv existe: ls venv/bin/activate (Linux/Mac) ou ls venv\Scripts\activate (Windows)
Verificar qual python esta sendo usado: which python (Linux/Mac) ou where python (Windows)

Soluciones:

Linux/Mac:
source venv/bin/activate

Windows:
venv\Scripts\activate

Forcar recriacao:
deactivate
rm -rf venv (Linux/Mac) ou rmdir /s venv (Windows)
python -m venv venv
source venv/bin/activate

---

### 1.3 Python Versao Incompativel

Sintoma:
SyntaxError: invalid syntax
TypeError: unsupported operand type(s)

Diagnostico:
python --version

Requisito: Python 3.9+ necessario.

Solucäo:
Instalar versao correta (Ubuntu/Debian):
sudo apt install python3.9 python3.9-venv python3.9-dev

Criar venv com versao especifica:
python3.9 -m venv venv

---

### 1.4 Requirements Nao Instalado

Sintoma:
ModuleNotFoundError: No module named 'requests'

Diagnostico:
pip list | grep requests
pip show requests

Solucao:
Com venv ativado:
pip install -r requirements.txt

Forcar reinstalacao:
pip install --force-reinstall -r requirements.txt

Se package especifico falhou:
pip install requests

---

## 2. Problemas de Execucao

### 2.1 Python nao encontrado

Sintoma:
bash: python: command not found
bash: python3: command not found

Diagnostico:
which python
which python3

Solucöes:

Linux (Ubuntu/Debian):
sudo apt update
sudo apt install python3 python3-pip python3-venv

Linux (Arch/Fedora):
Arch: sudo pacman -S python python-pip
Fedora: sudo dnf install python3 python3-pip

Windows:
Download em https://www.python.org/downloads/
Marcar "Add Python to PATH" durante instalacao

Mac:
brew install python

---

### 2.2 SyntaxError no Arquivo Python

Sintoma:
SyntaxError: invalid syntax
File "src/main.py", line 10
print("texto"

Diagnostico:
Abrir o arquivo na linha indicada
Verificar parenteses, aspas, colchetes desbalanceados

Solucao:
Instalar linter para detectar antes:
pip install pylint flake8

Analisar codigo:
flake8 src/

---

### 2.3 Script Nao Executa

Sintoma:
Nada acontece ao rodar python src/main.py

Diagnosticos:
Verificar permissao do arquivo: ls -la src/main.py
Verificar se arquivo esta vazio: wc -l src/main.py
Tentar execucao direta: ./src/main.py

Solucöes:

Atribuir permissao de execucao:
chmod +x src/main.py

Executar com python explícito:
python3 src/main.py

Checar erros ocultos:
python3 -u src/main.py

---

### 2.4 Encoding Unicode/UTF-8

Sintoma:
UnicodeEncodeError: 'charmap' codec can't encode character '\u00...'

Diagnostico:
locale charmap

Solucao:
Em codigo Python, sempre explicitar encoding:
with open(file, 'w', encoding='utf-8') as f:
    f.write(texto)

Ou configurar ambiente (Windows PowerShell):
$env:PYTHONIOENCODING="utf-8"

---

## 3. Problemas de Rede/Internet

### 3.1 ConnectionTimeout

Sintoma:
requests.exceptions.Timeout: HTTPConnectionPool... timed out

Diagnostico:
Testar conectividade geral: ping google.com
Testar acesso a API Steam especificamente: curl -I https://store.steampowered.com/api/featured/?cc=br

Solucöes:

Aumentar timeout no codigo:
Em src/fetcher.py, mudar:
self.timeout = 10 (para 30)

Verificar firewall/proxy:
Windows: netsh winsock reset
Linux: sudo iptables -L -n

Proxy configurado:
proxies = {
    'http': 'http://proxy.server:port',
    'https': 'https://proxy.server:port'
}
Passar para requests.get(proxies=proxies)

---

### 3.2 SSL/Certificate Error

Sintoma:
SSLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed

Diagnostico:
openssl s_client -connect store.steampowered.com:443

Solucöes:

Atualizar certificados:
Linux: sudo update-ca-certificates
Windows: certutil -generateSSTFromWU root.sst

No Python, desabilitar (temporariamente apenas):
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

---

### 3.3 Rate Limiting Steam API

Sintoma:
HTTPError: 429 Too Many Requests

Diagnostico:
Verificar headers de resposta: print(response.headers.get('Retry-After'))

Solucöes:

Aumentar delay entre requisicoes:
import time
time.sleep(5) (antes de cada chamada API)

Implementar retry com backoff:
import time
def fetch_with_retry(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            return requests.get(url, timeout=10)
        except requests.exceptions.RequestException:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)

---

## 4. Problemas de Permissao

### 4.1 Permission Denied ao Escrever Arquivos

Sintoma:
PermissionError: [Errno 13] Permission denied: 'steam_deals_cache.json'

Diagnostico:
Verificar permissões do diretório: ls -la .
Verificar dono do arquivo: stat steam_deals_cache.json

Solucöes:

Mudar permissões:
chmod u+w .
chmod -R u+w .

Rodar como usuário diferente:
Evitar rodar como sudo
sudo -u $USER python src/main.py

Salvar em pasta temporaria:
import tempfile
cache_file = tempfile.mktemp(suffix='.json')

---

### 4.2 Executar Python como Admin/Sudo

Sintoma:
Permission denied: '/usr/local/lib/python3.9/site-packages/requests'

Solução:

NUNCA usar sudo para pip! Em vez disso:

Usar virtual environment:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt (agora sem sudo)

Ou usar --user flag:
pip install --user -r requirements.txt

---

## 5. Problemas de Arquivo

### 5.1 Arquivo de Config não Encontrado

Sintoma:
FileNotFoundError: [Errno 2] No such file or directory: 'config/config.yaml'

Diagnostico:
ls -la config/
ls -la config/config.yaml

Solucöes:

Criar arquivo de config padrao:
touch config/config.yaml
Cole conteudo do exemplo no README.md

Usar valores padrao programaticamente:
config = load_config()
if not config:
    config = get_default_config()

---

### 5.2 Arquivo de Cache Corrompido

Sintoma:
JSONDecodeError: Expecting value: line 1 column 1 (char 0)

Diagnostico:
cat steam_deals_cache.json
python -m json.tool steam_deals_cache.json

Solucöes:

Limpar cache manualmente:
rm steam_deals_cache.json

No codigo, tratar erro gracefulmente:
try:
    with open(cache_file, 'r') as f:
        data = json.load(f)
except json.JSONDecodeError:
    print("Cache corrompido, usando fresh fetch")
    data = None

---

### 5.3 Caminhos Relativos vs Absolutos

Sintoma:
FileNotFoundError: No such file or directory: 'config/config.yaml'

Solucao:

Sempre usar Paths relativos ao script:
from pathlib import Path

# Get diretório onde o script está localizado
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config" / "config.yaml"
CACHE_FILE = BASE_DIR / "steam_deals_cache.json"

---

## 6. Problemas da API Steam

### 6.1 API Offline/Mudanca de Endpoint

Sintoma:
HTTPError: 404 Client Error: Not Found

Diagnostico:
Testar endpoints manualmente:
curl "https://store.steampowered.com/api/featured/?cc=br"
curl "https://store.steampowered.com/api/appdetails?appids=730"

Solucöes:

Usar fallback URL:
FEATURED_URL_PRIMARY = "https://store.steampowered.com/api/featured/?cc=br"
FEATURED_URL_FALLBACK = "https://api.steampowered.com/IEconService/GetFeaturedItems/v1"

try:
    response = requests.get(FEATURED_URL_PRIMARY)
except:
    response = requests.get(FEATURED_URL_FALLBACK)

Verificar status Steam:
https://steamstat.us/
https://twitter.com/SteamSystems

---

### 6.2 Dados Inconsistentes/Parciais

Sintoma:
Algumas promocoes aparecem, outras nao

Diagnostico:
Log estrutura completa da resposta:
import json
print(json.dumps(data, indent=2))

Solucöes:

Tratar dados faltantes com seguranca:
def safe_get(data, key, default=None):
    result = data
    for k in key.split('.'):
        if isinstance(result, dict):
            result = result.get(k, default)
        else:
            return default
    return result

Uso:
discount = safe_get(item, 'percent_discount', 0)

---

### 6.3 JSON Response Malformado

Sintoma:
JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2

Diagnostico:
Salvar raw response para inspecionar:
curl "https://store.steampowered.com/api/featured/?cc=br" > response.json
python -m json.tool response.json

Solucao:

Tratar erro e logar resposta crua:
try:
    data = response.json()
except json.JSONDecodeError as e:
    print(f"Response content: {response.text[:500]}")
    print(f"JSON error: {e}")
    return None

---

## 7. Debug Avançado

### 7.1 Habilitar Logs Verbosos

Solucao:
No inicio do main.py:
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

Em requests:
import http.client
http.client.HTTPConnection.debuglevel = 1

---

### 7.2 Usando Debugger

Solucao:

Usar pdb (Python Debugger):
import pdb; pdb.set_trace()
Colocar linha desejada para breakpoint

Comandos uteis:
n - Proxima linha
c - Continuar execucao
s - Step into funcao
l - Listar codigo
p x - Print variavel x
q - Quit debug

---

### 7.3 Profiling de Performance

Solucao:
Medir tempo de execucao:
python -m cProfile src/main.py > profile.out

Analisar resultados:
python -m pstats profile.out

---

## 8. Ferramentas de Diagnostico

### Scripts Auxiliares

check_env.sh (Linux/Mac):

#!/bin/bash
echo "=== AMBIENTE ==="
python --version
which python
echo ""
echo "=== VIRTUAL ENV ==="
[ -f "venv/bin/activate" ] && echo "Venv existe" || echo "Venv NAO existe"
echo ""
echo "=== DEPENDENCIAS ==="
pip list | grep -E "requests|PyYAML"
echo ""
echo "=== ARQUIVOS DO PROJETO ==="
ls -la src/*.py config/*.yaml 2>/dev/null || echo "Arquivos faltam!"
echo ""
echo "=== TESTE IMPORT ==="
python -c "import src.main; print('Imports OK')" 2>&1

---

check_env.bat (Windows):

@echo off
echo === AMBIENTE ===
python --version
where python
echo.
echo === VIRTUAL ENV ===
if exist venv\Scripts\activate (
    echo Venv existe
) else (
    echo Venv NAO existe
)
echo.
echo === DEPENDENCIAS ===
pip list | findstr /C:"requests" /C:"PyYAML"
echo.
echo === ARQUIVOS ===
dir src\*.py config\*.yaml /s
echo.
echo === TESTE IMPORT ===
python -c "import src.main; print('Imports OK')"
pause

---

quick_test.py (Script de teste rapido):

#!/usr/bin/env python3
Teste rápido dos componentes principais.

import sys
from pathlib import Path

# Testar imports
tests = [
    ("fetcher", "from fetcher import fetch_featured_deals"),
    ("parser", "from parser import extract_high_value_deals"),
    ("cache", "from cache import save_cache, load_cache"),
    ("reporter", "from reporter import display_cli"),
]

print("Testando imports...")
all_pass = True
for name, code in tests:
    try:
        exec(code)
        print(f"  PASS {name}")
    except Exception as e:
        print(f"  FAIL {name}: {e}")
        all_pass = False

sys.exit(0 if all_pass else 1)

---

### Linhas de Comando uteis

Verificar dependencias quebradas:
pip check

Encontrar arquivos Python nao formatados:
find . -name "*.py" -type f | head -20

Contar linhas de codigo:
wc -l src/*.py

Buscar strings especificas:
grep -rn "TODO" src/
grep -rn "FIXME" src/

Encontrar arquivos grandes (pode ser cache):
du -sh * | sort -hr | head -10

Verificar estado Git:
git status
git log --oneline -5

---

## FAQ Rápido

P: Como verifico se a API Steam esta funcionando?
R: curl "https://store.steampowered.com/api/featured/?cc=br"

P: Onde vejo logs de erro?
R: Arquivo debug.log se habilitado, ou console padrao.

P: Como limpo cache completo?
R: rm -f steam_deals_cache.json deal_report.html

P: Como reinstalo tudo do zero?
R: 
deactivate
rm -rf venv *.json *.html
git reset --hard HEAD
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

P: E se nada funcionar?
R: Abra issue no GitHub com logs completos e output do check_env.sh

---

## Historico de Atualizacao

Data: 08 Jul 2026
Versao: 1.0
Mudanca: Versao inicial

---

Ultima atualizacao: 08 Jul 2026