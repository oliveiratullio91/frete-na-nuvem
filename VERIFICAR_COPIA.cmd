@echo off
setlocal
cd /d "%~dp0"
"%~dp0ferramentas\node.exe" "%~dp0scripts\verificar-copia.mjs"
set "checkResult=%errorlevel%"
echo.
pause
exit /b %checkResult%
