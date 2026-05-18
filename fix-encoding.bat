@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Reparation encodage UTF-8 du site PCSM-CI...
python tools\enforce-utf8.py
if errorlevel 1 (
  echo.
  echo ERREUR : des caracteres suspects subsistent. Voir la liste ci-dessus.
  pause
  exit /b 1
)
echo.
echo Termine. Rechargez la page dans le navigateur (Ctrl+F5).
pause
