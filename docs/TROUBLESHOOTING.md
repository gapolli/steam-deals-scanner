# Troubleshooting - Steam Deals Scanner

Comprehensive guide to resolving common project issues.

---

## Index

1. Environment Issues
2. Execution Issues
3. Network/Internet Issues
4. Permission Issues
5. File Issues
6. Steam API Issues
7. Advanced Debugging
8. Diagnostic Tools

---

## 1. Environment Issues

### 1.1 ModuleNotFoundError: No module named 'src'

Symptom:
`ModuleNotFoundError: No module named 'src'`

Cause: Python does not recognize `src` as a package when executed directly.

Solutions:

Option A - Fix imports:
In `src/main.py`, change:
```python
from src.fetcher import ...
from src.parser import ...
```
To:
```python
from fetcher import ...
from parser import ...
```

Option B - Use module flag:
```bash
cd ..
python -m src.main
```

Option C - Add to PYTHONPATH:
```bash
export PYTHONPATH="${PYTHONPATH:+${PYTHONPATH}:}$(pwd)"
python src/main.py
```

---

### 1.2 Virtual Environment Does Not Activate

Symptom:
`(venv)` does not appear in the prompt or `pip` commands install globally.

Diagnosis:
Verify if venv exists: `ls venv/bin/activate` (Linux/Mac) or `ls venv\Scripts\activate` (Windows)
Verify which python is being used: `which python` (Linux/Mac) or `where python` (Windows)

Solutions:

Linux/Mac:
```bash
source venv/bin/activate
```

Windows:
```powershell
venv\Scripts\activate
```

Force recreation:
```bash
deactivate
rm -rf venv # Linux/Mac
# rmdir /s venv (Windows)
python -m venv venv
source venv/bin/activate
```

---

### 1.3 Incompatible Python Version

Symptom:
`SyntaxError: invalid syntax`
`TypeError: unsupported operand type(s)`

Diagnosis:
```bash
python --version
```

Requirement: Python 3.9+ is mandatory.

Solution:
Install the correct version (Ubuntu/Debian):
```bash
sudo apt install python3.9 python3.9-venv python3.9-dev
```

Create venv with a specific version:
```bash
python3.9 -m venv venv
```

---

### 1.4 Requirements Not Installed

Symptom:
`ModuleNotFoundError: No module named 'requests'`

Diagnosis:
```bash
pip list | grep requests
pip show requests
```

Solution:
With venv activated:
```bash
pip install -r requirements.txt
```

Force reinstallation:
```bash
pip install --force-reinstall -r requirements.txt
```

If a specific package failed:
```bash
pip install requests
```

---

## 2. Execution Issues

### 2.1 Python Not Found

Symptom:
`bash: python: command not found`
`bash: python3: command not found`

Diagnosis:
```bash
which python
which python3
```

Solutions:

Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Linux (Arch/Fedora):
*   Arch: `sudo pacman -S python python-pip`
*   Fedora: `sudo dnf install python3 python3-pip`

Windows:
Download from https://www.python.org/downloads/
Check "Add Python to PATH" during installation.

Mac:
```bash
brew install python
```

---

### 2.2 SyntaxError in Python File

Symptom:
```text
SyntaxError: invalid syntax
File "src/main.py", line 10
print("text"
```

Diagnosis:
Open the file at the indicated line.
Check for unbalanced parentheses, quotes, or brackets.

Solution:
Install a linter to detect issues beforehand:
```bash
pip install pylint flake8
```

Analyze code:
```bash
flake8 src/
```

---

### 2.3 Script Does Not Run

Symptom:
Nothing happens when running `python src/main.py`

Diagnosis:
Verify file permissions: `ls -la src/main.py`
Verify if the file is empty: `wc -l src/main.py`
Try direct execution: `./src/main.py`

Solutions:

Assign execution permission:
```bash
chmod +x src/main.py
```

Execute with explicit python:
```bash
python3 src/main.py
```

Check hidden errors:
```bash
python3 -u src/main.py
```

---

### 2.4 Unicode/UTF-8 Encoding

Symptom:
`UnicodeEncodeError: 'charmap' codec can't encode character '\u00...'`

Diagnosis:
```bash
locale charmap
```

Solution:
In Python code, always specify the encoding explicitly:
```python
with open(file, 'w', encoding='utf-8') as f:
    f.write(text)
```

Or configure the environment (Windows PowerShell):
```powershell
$env:PYTHONIOENCODING="utf-8"
```

---

## 3. Network/Internet Issues

### 3.1 ConnectionTimeout

Symptom:
`requests.exceptions.Timeout: HTTPConnectionPool... timed out`

Diagnosis:
Test general connectivity: `ping google.com`
Test access to the Steam API specifically: `curl -I https://store.steampowered.com/api/featured/?cc=br`

Solutions:

Increase timeout in the code:
In `src/fetcher.py`, change the timeout parameters inside `requests.get()`.

Verify firewall/proxy:
*   Windows: `netsh winsock reset`
*   Linux: `sudo iptables -L -n`

Configured Proxy:
```python
proxies = {
    'http': 'http://proxy.server:port',
    'https': 'https://proxy.server:port'
}
```
Pass it to `requests.get(proxies=proxies)`

---

## 3.2 SSL/Certificate Error

Symptom:
`SSLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed`

Diagnosis:
```bash
openssl s_client -connect store.steampowered.com:443
```

Solutions:

Update certificates:
*   Linux: `sudo update-ca-certificates`
*   Windows: `certutil -generateSSTFromWU root.sst`

In Python, disable (temporarily only):
```python
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
```

---

### 3.3 Steam API Rate Limiting

Symptom:
`HTTPError: 429 Too Many Requests`

Diagnosis:
Check response headers: `print(response.headers.get('Retry-After'))`

Solutions:

Increase delay between requests:
```python
import time
time.sleep(5)
```

Implement retry with backoff:
```python
import time
def fetch_with_retry(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            return requests.get(url, timeout=10)
        except requests.exceptions.RequestException:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)
```

---

## 4. Permission Issues

### 4.1 Permission Denied When Writing Files

Symptom:
`PermissionError: [Errno 13] Permission denied: 'cache/steam_deals_cache.json'`

Diagnosis:
Verify directory permissions: `ls -la .`
Verify file owner: `stat cache/steam_deals_cache.json`

Solutions:

Change permissions:
```bash
chmod u+w .
chmod -R u+w .
```

Run as a different user:
Avoid running as `sudo`.
```bash
sudo -u $USER python src/main.py
```

---

### 4.2 Running Python as Admin/Sudo

Symptom:
`Permission denied: '/usr/local/lib/python3.9/site-packages/requests'`

Solution:

NEVER use `sudo` for `pip`! Instead:

Use a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Or use the `--user` flag:
```bash
pip install --user -r requirements.txt
```

---

## 5. File Issues

### 5.1 Configuration File Not Found

Symptom:
`FileNotFoundError: [Errno 2] No such file or directory: 'config/config.yaml'`

Diagnosis:
```bash
ls -la config/
ls -la config/config.yaml
```

Solutions:

Create a default config file:
```bash
touch config/config.yaml
```

---

### 5.2 Corrupted Cache File

Symptom:
`JSONDecodeError: Expecting value: line 1 column 1 (char 0)`

Diagnosis:
```bash
cat cache/steam_deals_cache.json
python -m json.tool cache/steam_deals_cache.json
```

Solutions:

Clear cache manually:
```bash
rm cache/steam_deals_cache.json
```

Handle the error gracefully in code:
```python
try:
    with open(cache_file, 'r') as f:
        data = json.load(f)
except json.JSONDecodeError:
    print("Corrupted cache, using fresh fetch")
    data = None
```

---

### 5.3 Relative vs Absolute Paths

Symptom:
`FileNotFoundError: No such file or directory: 'config/config.yaml'`

Solution:

Always use Paths relative to the script location:
```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config" / "config.yaml"
CACHE_FILE = BASE_DIR / "cache" / "steam_deals_cache.json"
```

---

## 6. Steam API Issues

### 6.1 API Offline/Endpoint Changes

Symptom:
`HTTPError: 404 Client Error: Not Found`

Diagnosis:
Test endpoints manually:
```bash
curl "https://store.steampowered.com/api/featured/?cc=br"
curl "https://store.steampowered.com/api/appdetails?appids=730"
```

Solutions:

Use fallback URL:
```python
FEATURED_URL_PRIMARY = "https://store.steampowered.com/api/featured/?cc=br"
FEATURED_URL_FALLBACK = "https://api.steampowered.com/IEconService/GetFeaturedItems/v1"

try:
    response = requests.get(FEATURED_URL_PRIMARY)
except requests.RequestException:
    response = requests.get(FEATURED_URL_FALLBACK)
```

Check Steam server status:
*   https://steamstat.us/
*   https://twitter.com/SteamSystems

---

### 6.2 Inconsistent/Partial Data

Symptom:
Some promotions appear while others are missing.

Diagnosis:
Log the full structure of the response:
```python
import json
print(json.dumps(data, indent=2))
```

Solutions:

Handle missing data safely:
```python
def safe_get(data, key_path, default=None):
    result = data
    for k in key_path.split('.'):
        if isinstance(result, dict):
            result = result.get(k, default)
        else:
            return default
    return result

# Usage:
discount = safe_get(item, 'percent_discount', 0)
```

---

### 6.3 Malformed JSON Response

Symptom:
`JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2`

Diagnosis:
Save raw response to inspect:
```bash
curl "https://store.steampowered.com/api/featured/?cc=br" > response.json
python -m json.tool response.json
```

Solution:

Handle error and log raw response snippet:
```python
try:
    data = response.json()
except json.JSONDecodeError as e:
    print(f"Response content snippet: {response.text[:500]}")
    print(f"JSON error: {e}")
    return None
```

---

## 7. Database, Supabase & Make Integration Failures

### 7.1 KeyError: 'original_price' or 'url' during Execution
*   **Cause**: Incoming mock testing arrays or payload dictionaries are structured without matching required schemas.
*   **Solution**: Ensure your raw mock structures match production data profiles exactly, passing valid fallback keys.

### 7.2 HTTP 401/403 Unauthorized or 404 Not Found on Sync
*   **Cause**: Invalid environment key values or misspelled URLs targeting root domains rather than subdomains.
*   **Solution**: Run our automated isolation diagnostic tool directly from your project tree:
    ```bash
    python -m tools.quick_db_test
    ```
*   Ensure your `SUPABASE_URL` explicitly points to your dedicated host subdomain (`https://supabase.co`) without trailing path extensions.

### 7.3 Make Module Error: "References non-existing module [module ID 1]"
*   **Cause**: The sequence IDs inside data structures (e.g. `{{1.name}}`) reference a shifted or deleted upstream canvas step.
*   **Solution**: Wipe out the hardcoded tag and select parameters dynamically from the interactive floating pop-up window mapped to your current `Supabase: Watch Records` block ID.

### 7.4 Telegram Bot Alert: HTTP 400 Bad Request / Warning Triangle on Make
*   **Cause**: Providing raw username strings (e.g. `@username`) in the Chat ID window or triggering un-initiated bot endpoints.
*   **Solution**: Fire a message to official tracking nodes like `@userinfobot` to grab your absolute integer identifier code. Open a private chat with your custom application bot and hit `/start` to assign permissions before running the orchestration cycle.

---

## 8. Advanced Debugging

### 8.1 Enable Verbose Logging

Solution:
At the beginning of `src/main.py`:
```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

For detailed network debugging in `requests`:
```python
import http.client
http.client.HTTPConnection.debuglevel = 1
```

---

### 8.2 Using the Debugger

Solution:

Use pdb (Python Debugger) by adding breakpoints directly:
```python
import pdb; pdb.set_trace()
```

Useful debugging commands:
*   `n` - Next line
*   `c` - Continue execution
*   `s` - Step into function
*   `l` - List code context
*   `p x` - Print variable x
*   `q` - Quit debugger

---

### 8.3 Performance Profiling

Solution:
Measure execution runtime metrics:
```bash
python -m cProfile src/main.py > profile.out
```

Analyze profiling results:
```bash
python -m pstats profile.out
```

---

## 9. Diagnostic Tools

### Auxiliary Scripts

`check_env.sh` (Linux/Mac):
```bash
#!/bin/bash
echo "=== ENVIRONMENT ==="
python --version
which python
echo ""
echo "=== VIRTUAL ENV ==="
[ -f "venv/bin/activate" ] && echo "Venv exists" || echo "Venv DOES NOT exist"
echo ""
echo "=== DEPENDENCIES ==="
pip list | grep -E "requests|PyYAML|pytest"
echo ""
echo "=== PROJECT FILES ==="
ls -la src/*.py config/*.yaml tools/*.py 2>/dev/null || echo "Files are missing!"
echo ""
echo "=== IMPORT TEST ==="
python -m src.main --help > /dev/null && echo "Imports OK" || echo "Imports FAILED"
```

`check_env.bat` (Windows):
```cmd
@echo off
echo === ENVIRONMENT ===
python --version
where python
echo.
echo === VIRTUAL ENV ===
if exist venv\Scripts\activate (
    echo Venv exists
) else (
    echo Venv DOES NOT exist
)
echo.
echo === DEPENDENCIES ===
pip list | findstr /C:"requests" /C:"PyYAML" /C:"pytest"
echo.
echo === PROJECT FILES ===
dir src\*.py config\*.yaml tools\*.py /s
echo.
echo === IMPORT TEST ===
python -m src.main --help
pause
```

`quick_db_test.py` (Live relational connection validation tool inside `tools/`):
```python
import os
import sys
from src.database import upload_deals_to_supabase

def run_live_database_check():
    print("Initializing live Supabase connectivity check...")
    
    supabase_url = os.environ.get("SUPABASE_URL")
    supabase_key = os.environ.get("SUPABASE_KEY")
    
    if not supabase_url or not supabase_key:
        print("ERROR: Environmental variables 'SUPABASE_URL' or 'SUPABASE_KEY' are missing.")
        sys.exit(1)
        
    print(f"Targeting cloud URL endpoint: {supabase_url}")
    
    mock_deal = [{
        "app_id": 999999,
        "name": "Database Connectivity Connection Test Game",
        "discount_percent": 99,
        "original_price": 100.00,
        "final_price": 1.00,
        "url": "https://steampowered.com",
        "is_mega_deal": True
    }]
    
    success = upload_deals_to_supabase(
        deals=mock_deal,
        supabase_url=supabase_url,
        supabase_key=supabase_key
    )
    
    if success:
        print("\nSUCCESS: Connection confirmed! Rows transmitted and inserted into Supabase safely.")
        sys.exit(0)
    else:
        print("\nFAILURE: Communication with Supabase dropped or tables reject parameters.")
        sys.exit(1)

if __name__ == "__main__":
    run_live_database_check()
```

---

### Useful Command Lines

Check for broken dependencies:
```bash
pip check
```

Find unformatted Python files:
```bash
find . -name "*.py" -type f | head -20
```

Count total lines of code:
```bash
wc -l src/*.py
```

Find specific target tracking strings:
```bash
grep -rn "TODO" src/
grep -rn "FIXME" src/
```

Locate oversized files (large cache assets):
```bash
du -sh * | sort -hr | head -10
```

Verify Git tracking states:
```bash
git status
git log --oneline -5
```

---

## Quick FAQ

**Q: How do I verify if the Steam API is operational?**
A: Run `curl -I "https://store.steampowered.com/api/featured/?cc=br"`

**Q: Where can I review execution error logs?**
A: Inside the generated `logs/scanner.log` file or console output stream.

**Q: How do I completely clear all compiled local assets?**
A: Run `rm -rf cache/* reports/* logs/*`

**Q: How do I perform a clean reinstall from scratch?**
```bash
deactivate
rm -rf venv cache/ reports/ logs/
git reset --hard HEAD
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Q: What if nothing works?**
A: Open an issue on GitHub attaching full log traces and the output profile from `check_env.sh`.

---

## Update History

*   **Date**: 09 Jul 2026
*   **Version**: 1.3
*   **Changes**: Extended integration guides to handle multi-channel Make setups. Documented Telegram interface token behaviors, Chat ID constraints, and real-time database smoke injection testing tools.

---
Last update: 09 Jul 2026
