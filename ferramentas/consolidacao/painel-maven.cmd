@echo off
rem Painel + fila Maven puro. Veja os exemplos: painel-maven.cmd --help
chcp 65001 >nul
set "PY=E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 "%~dp0painel_maven.py" %*
