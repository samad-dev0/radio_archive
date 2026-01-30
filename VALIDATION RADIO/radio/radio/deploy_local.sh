#!/bin/bash

# Script de déploiement local pour Radio Archive
# Exécutez ce script pour initialiser l'application

echo "========================================"
echo "Déploiement local - Radio Archive"
echo "========================================"
echo ""

# Vérifier que Python est installé
if ! command -v python3 &> /dev/null; then
    echo "✗ Python n'est pas installé!"
    exit 1
fi

python3 --version
echo "✓ Python est installé"

echo ""
echo "[1/5] Installation des dépendances..."
pip install -r requirements.txt --upgrade

echo ""
echo "[2/5] Exécution des migrations..."
python3 manage.py makemigrations
python3 manage.py migrate

echo ""
echo "[3/5] Collecte des fichiers statiques..."
python3 manage.py collectstatic --noinput

echo ""
echo "[4/5] Création des répertoires de médias..."
mkdir -p media/audio_files

echo ""
echo "[5/5] Vérification de la base de données..."

# Vérifier si un superuser existe
superuser_exists=$(python3 manage.py shell -c "
from django.contrib.auth.models import User
if User.objects.filter(is_superuser=True).exists():
    print('exists')
else:
    print('not_exists')
" 2>/dev/null)

if [ "$superuser_exists" = "not_exists" ]; then
    echo ""
    echo "Aucun superuser n'existe. Création d'un superuser..."
    echo "Veuillez saisir les informations suivantes:"
    echo ""
    python3 manage.py createsuperuser
else
    echo "✓ Un superuser existe déjà"
fi

echo ""
echo "========================================"
echo "Installation terminée! ✓"
echo "========================================"
echo ""
echo "Pour démarrer le serveur, exécutez:"
echo "python3 manage.py runserver"
echo ""
echo "Accédez à l'application:"
echo "  • http://localhost:8000 - Application"
echo "  • http://localhost:8000/admin - Admin Django"
echo ""
