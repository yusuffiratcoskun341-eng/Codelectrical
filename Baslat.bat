@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    py -3 -m venv .venv 2>nul
    if errorlevel 1 python -m venv .venv
)
if not exist ".venv\Scripts\python.exe" (
    echo Python 3 bulunamadi. https://www.python.org/downloads/ adresinden kurun.
    pause
    exit /b 1
)
if not exist ".venv\kurulum.ok" (
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo Kurulum basarisiz. Internet baglantisini kontrol edin.
        pause
        exit /b 1
    )
    echo OK>".venv\kurulum.ok"
)
".venv\Scripts\python.exe" -m streamlit run codelectrical.py --server.address localhost --server.headless false --browser.gatherUsageStats false
pause
