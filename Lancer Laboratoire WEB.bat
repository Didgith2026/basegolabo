@echo off
chcp 65001 >nul
title Laboratoire WEB - serveur local
cd /d "%~dp0"
echo.
echo   Laboratoire WEB : essais et controles
echo   Adresse sur ce PC :  http://localhost:8791
echo   (fermez cette fenetre pour arreter le serveur)
echo.
start "" http://localhost:8791
where python >nul 2>&1 && (python -m http.server 8791) || (py -m http.server 8791)
pause
