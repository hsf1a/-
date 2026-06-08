@echo off
cd /d "%~dp0frontend"
echo ==============================
echo   影觅 - 前端启动中...
echo   地址: http://localhost:5173
echo ==============================
npx vite --host
pause
