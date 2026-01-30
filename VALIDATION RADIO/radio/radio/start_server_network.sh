#!/bin/bash

# Script pour démarrer l'application Radio Archive accessible en réseau local
# Vous pourrez y accéder depuis d'autres ordinateurs via l'adresse IP

echo ""
echo "========================================"
echo "Radio Archive - Démarrage Réseau Local"
echo "========================================"
echo ""

# Obtenir l'adresse IP locale (pour macOS/Linux)
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | head -1 | awk '{print $2}')
else
    # Linux
    IP=$(hostname -I | awk '{print $1}')
fi

echo ""
echo "Adresse IP de cette machine: $IP"
echo ""
echo "Démarrage du serveur sur 0.0.0.0:8000"
echo "Accessible à partir de:"
echo "  - Cette machine: http://127.0.0.1:8000"
echo "  - Réseau local: http://$IP:8000"
echo ""
echo "Attendez quelques secondes pour que le serveur démarre..."
echo ""

python manage.py runserver 0.0.0.0:8000
