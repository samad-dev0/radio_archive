@echo off
REM Script pour démarrer l'application Radio Archive accessible en réseau local
REM Vous pourrez y accéder depuis d'autres ordinateurs via l'adresse IP

cd /d "%~dp0"

echo.
echo ========================================
echo Radio Archive - Démarrage Réseau Local
echo ========================================
echo.

REM Afficher l'IP locale
for /f "tokens=2 delims=:" %%A in ('ipconfig ^| findstr /i "ipv4.*192" ^| findstr /v "192.168.137.1"') do (
    for /f "tokens=1" %%B in ("%%A") do (
        set IP=%%B
    )
)

if not defined IP (
    for /f "tokens=2 delims=:" %%A in ('ipconfig ^| findstr /i "adresse ipv4"') do (
        set "IP=%%A"
        set "IP=!IP: =!"
    )
)

echo.
echo Adresse IP de cette machine: %IP%
echo.
echo Démarrage du serveur sur 0.0.0.0:8000
echo Accessible à partir de:
echo   - Cette machine: http://127.0.0.1:8000
echo   - Réseau local: http://%IP%:8000
echo.
echo Attendez quelques secondes pour que le serveur démarre...
echo.

python manage.py runserver 0.0.0.0:8000

pause
