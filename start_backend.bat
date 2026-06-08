@echo off
cd /d "%~dp0backend"
echo ==============================
echo   影觅 - 后端启动中...
echo   API: http://localhost:8000
echo   文档: http://localhost:8000/docs
echo ==============================
python -m uvicorn app.main:app --reload --port 8000
pause
