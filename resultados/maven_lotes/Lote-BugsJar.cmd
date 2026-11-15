@echo off
rem Abre o painel do lote Maven do Bugs.jar (gerado por painel.py --instalar)
cd /d "E:\Documentos\GitHub\bugs-dot-jar\maven_lotes"
where wt >nul 2>nul
if %errorlevel%==0 (start "" wt -w new --title "Lote Bugs.jar" "C:\Python314\python.exe" "E:\Documentos\GitHub\bugs-dot-jar\maven_lotes\painel.py" %*) else (start "Lote Bugs.jar" "C:\Python314\python.exe" "E:\Documentos\GitHub\bugs-dot-jar\maven_lotes\painel.py" %*)
