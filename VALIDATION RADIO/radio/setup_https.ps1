$certDir = ".\radio\radio\certs"
if (-not (Test-Path $certDir)) {
    New-Item -ItemType Directory -Path $certDir | Out-Null
    Write-Host "OK - Dossier cree" -ForegroundColor Green
}

$keyFile = "$certDir\server.key"
$certFile = "$certDir\server.crt"

if ((Test-Path $keyFile) -and (Test-Path $certFile)) {
    Write-Host "OK - Certificat existe deja" -ForegroundColor Green
} else {
    Write-Host "Generation du certificat..." -ForegroundColor Yellow
    openssl req -x509 -newkey rsa:2048 -keyout $keyFile -out $certFile -days 30 -nodes -subj "/C=FR/ST=State/L=City/O=Radio/CN=192.168.1.69"
    
    if ($?) {
        Write-Host "OK - Certificat genere!" -ForegroundColor Green
        Write-Host "Cle privee: $keyFile" -ForegroundColor Cyan
        Write-Host "Certificat: $certFile" -ForegroundColor Cyan
    } else {
        Write-Host "ERREUR - Generation du certificat" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "Installation de django-sslserver..." -ForegroundColor Cyan
pip install django-sslserver

Write-Host ""
Write-Host "OK - Configuration HTTPS terminee!" -ForegroundColor Green
Write-Host ""
Write-Host "Pour lancer le serveur HTTPS:" -ForegroundColor Yellow
Write-Host "python manage.py runsslserver 0.0.0.0:8443 --certificate .\certs\server.crt --key .\certs\server.key" -ForegroundColor White
Write-Host ""
Write-Host "Acces: https://192.168.1.69:8443/archive/add_audio/" -ForegroundColor White
