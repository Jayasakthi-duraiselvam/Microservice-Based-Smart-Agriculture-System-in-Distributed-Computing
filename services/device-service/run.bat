@echo off
REM Activate venv if present, then run uvicorn
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)
REM Start uvicorn on port 8001
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
