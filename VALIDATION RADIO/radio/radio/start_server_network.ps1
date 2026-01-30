# Script PowerShell pour démarrer l'application Radio Archive accessible en réseau local

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Radio Archive - Démarrage Réseau Local" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Obtenir l'adresse IP locale
$IPs = Get-NetIPAddress -AddressFamily IPv4 -Type Unicast | Where-Object { $_.IPAddress -notmatch "^127\." }
$IP = $IPs[0].IPAddress

if (-not $IP) {
    Write-Host "Erreur: Impossible de déterminer l'adresse IP" -ForegroundColor Red
    exit
}

Write-Host ""
Write-Host "Adresse IP de cette machine: $IP" -ForegroundColor Green
Write-Host ""
Write-Host "Démarrage du serveur sur 0.0.0.0:8000" -ForegroundColor Yellow
Write-Host ""
Write-Host "Accessible à partir de:" -ForegroundColor Cyan
Write-Host "  - Cette machine: http://127.0.0.1:8000" -ForegroundColor Yellow
Write-Host "  - Réseau local: http://$IP:8000" -ForegroundColor Yellow
Write-Host ""
Write-Host "Attendez quelques secondes pour que le serveur démarre..." -ForegroundColor Yellow
Write-Host ""

Set-Location (Split-Path -Parent $MyInvocation.MyCommand.Definition)
python manage.py runserver 0.0.0.0:8000
