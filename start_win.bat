@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe python -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python -m pip install -q qiskit matplotlib pylatexenc
if errorlevel 1 goto fail
.venv\Scripts\python quantum_coin.py
if errorlevel 1 goto fail
pause
exit /b 0
:fail
echo Something failed. Check that Python 3.10+ is installed and on PATH.
pause
exit /b 1
