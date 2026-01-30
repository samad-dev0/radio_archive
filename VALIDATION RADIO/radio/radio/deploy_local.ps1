# Script de déploiement local pour Radio Archive
# Exécutez ce script dans PowerShell pour initialiser l'application

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Déploiement local - Radio Archive" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier que Python est installé
try {
    python --version
    Write-Host "✓ Python est installé" -ForegroundColor Green
} catch {
    Write-Host "✗ Python n'est pas installé!" -ForegroundColor Red
    exit
}

Write-Host ""
Write-Host "[1/5] Installation des dépendances..." -ForegroundColor Yellow
pip install -r requirements.txt --upgrade

Write-Host ""
Write-Host "[2/5] Exécution des migrations..." -ForegroundColor Yellow
python manage.py makemigrations
python manage.py migrate

Write-Host ""
Write-Host "[3/5] Collecte des fichiers statiques..." -ForegroundColor Yellow
python manage.py collectstatic --noinput

Write-Host ""
Write-Host "[4/5] Création des répertoires de médias..." -ForegroundColor Yellow
if (-not (Test-Path "media")) {
    New-Item -ItemType Directory -Path "media" | Out-Null
}
if (-not (Test-Path "media/audio_files")) {
    New-Item -ItemType Directory -Path "media/audio_files" | Out-Null
}

Write-Host ""
Write-Host "[5/5] Vérification de la base de données..." -ForegroundColor Yellow

# Vérifier si un superuser existe
$superuser_check = python -c "
from django.contrib.auth.models import User
if User.objects.filter(is_superuser=True).exists():
    print('exists')
else:
    print('not_exists')
" 2>$null

if ($superuser_check -eq "not_exists") {
    Write-Host ""
    Write-Host "Aucun superuser n'existe. Création d'un superuser..." -ForegroundColor Yellow
    Write-Host "Veuillez saisir les informations suivantes:" -ForegroundColor Cyan
    Write-Host ""
    
    $username = Read-Host "Nom d'utilisateur"
    $email = Read-Host "Email"
    
    $password1 = Read-Host "Mot de passe" -AsSecureString
    $password1_plain = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto([System.Runtime.InteropServices.Marshal]::SecureStringToCoTaskMemUnicode($password1))
    
    python manage.py createsuperuser --username $username --email $email --noinput
    python -c "
from django.contrib.auth.models import User
user = User.objects.get(username='$username')
user.set_password('$password1_plain')
user.save()
print('Superuser créé avec succès!')
"
} else {
    Write-Host "✓ Un superuser existe déjà" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Installation terminée! ✓" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Pour démarrer le serveur, exécutez:" -ForegroundColor Cyan
Write-Host "python manage.py runserver" -ForegroundColor Yellow
Write-Host ""
Write-Host "Accédez à l'application:" -ForegroundColor Cyan
Write-Host "  • http://localhost:8000 - Application" -ForegroundColor Yellow
Write-Host "  • http://localhost:8000/admin - Admin Django" -ForegroundColor Yellow
Write-Host ""
