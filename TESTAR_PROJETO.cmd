@echo off
setlocal
cd /d "%~dp0"
"%~dp0ferramentas\node.exe" "%~dp0testar-worker.mjs"
if errorlevel 1 goto falha
"%~dp0ferramentas\node.exe" "%~dp0scripts\verificar-animacao.mjs"
if errorlevel 1 goto falha
echo.
echo Testes do site e da animacao aprovados.
pause
exit /b 0
:falha
echo.
echo Um teste falhou. Confira a mensagem acima.
pause
exit /b 1
