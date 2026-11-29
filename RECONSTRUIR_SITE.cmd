@echo off
setlocal
cd /d "%~dp0"
"%~dp0ferramentas\node.exe" "%~dp0scripts\montar-worker.mjs"
set "buildResult=%errorlevel%"
echo.
if "%buildResult%"=="0" (echo Site reconstruido em worker.mjs.) else (echo Falha na reconstrucao.)
pause
exit /b %buildResult%
