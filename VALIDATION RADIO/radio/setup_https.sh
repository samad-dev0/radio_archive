#!/bin/bash
# Script pour configurer HTTPS avec Django
# Génère un certificat SSL auto-signé

echo "🔐 Génération d'un certificat SSL auto-signé..."

# Vérifier si OpenSSL est disponible
if ! command -v openssl &> /dev/null; then
    echo "❌ OpenSSL n'est pas installé!"
    echo "Installez-le avec: sudo apt-get install openssl (Ubuntu/Debian)"
    exit 1
fi

echo "✅ OpenSSL trouvé: $(openssl version)"

# Créer le dossier des certificats
CERT_DIR="./radio/radio/certs"
mkdir -p "$CERT_DIR"
echo "✅ Dossier créé: $CERT_DIR"

# Génère la clé privée et le certificat
KEY_FILE="$CERT_DIR/server.key"
CERT_FILE="$CERT_DIR/server.crt"

if [[ -f "$KEY_FILE" ]] && [[ -f "$CERT_FILE" ]]; then
    echo "✅ Certificat existe déjà"
else
    echo "Génération du certificat (30 jours)..."
    openssl req -x509 -newkey rsa:2048 -keyout "$KEY_FILE" -out "$CERT_FILE" -days 30 -nodes \
        -subj "/C=FR/ST=State/L=City/O=Radio/CN=192.168.1.69"
    
    if [[ $? -eq 0 ]]; then
        echo "✅ Certificat généré avec succès!"
        echo "   Clé privée: $KEY_FILE"
        echo "   Certificat: $CERT_FILE"
    else
        echo "❌ Erreur lors de la génération du certificat"
        exit 1
    fi
fi

# Installer les dépendances Django pour HTTPS
echo ""
echo "📦 Installation des dépendances HTTPS..."
pip install django-sslserver

echo ""
echo "✅ Configuration HTTPS terminée!"
echo ""
echo "Pour lancer le serveur HTTPS, exécutez:"
echo "python manage.py runsslserver 0.0.0.0:8443 --certificate ./certs/server.crt --key ./certs/server.key"
echo ""
echo "Accédez ensuite via: https://192.168.1.69:8443/archive/add_audio/"
