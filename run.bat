@echo off
echo Starting Restaurant AI Server...
venv\Scripts\python.exe -m uvicorn app.main:app --reload
pause
