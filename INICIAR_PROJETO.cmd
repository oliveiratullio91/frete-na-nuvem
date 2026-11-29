@echo off
setlocal
cd /d "%~dp0"
title Frete na Nuvem - Projeto portatil
if not exist "ferramentas\node.exe" (
  echo O executavel portatil nao foi encontrado em ferramentas\node.exe.
  echo Copie a pasta completa do projeto, sem separar os arquivos.
  pause
  exit /b 1
)
"%~dp0ferramentas\node.exe" "%~dp0scripts\iniciar-portatil.mjs" %*
if errorlevel 1 (
  echo.
  echo Nao foi possivel iniciar. Confira a mensagem acima.
  pause
  exit /b 1
)
