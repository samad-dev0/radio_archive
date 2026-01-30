#!/usr/bin/env python
"""
Serveur HTTPS personnalisé pour Django
Permet de lancer le serveur de développement en HTTPS
"""

import os
import sys
import ssl
from pathlib import Path

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'radio_archive.settings')

import django
django.setup()

from django.core.wsgi import get_wsgi_application
from wsgiref.simple_server import WSGIRequestHandler, make_server

if __name__ == "__main__":
    # Appeler le serveur runserver avec les paramètres SSL
    cert_file = Path("../certs/server.crt")
    key_file = Path("../certs/server.key")
    
    if not cert_file.exists() or not key_file.exists():
        print("❌ Certificats non trouvés!")
        print(f"Cherchés à: {cert_file.absolute()}")
        print("Exécutez d'abord: python setup_https.py")
        sys.exit(1)
    
    print("🔐 Lancement du serveur HTTPS sur 0.0.0.0:8443...")
    print(f"Accédez via: https://192.168.1.69:8443/")
    
    # Configuration SSL
    ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ssl_context.load_cert_chain(str(cert_file), str(key_file))
    
    # Créer le serveur WSGI
    app = get_wsgi_application()
    httpd = make_server('0.0.0.0', 8443, app)
    httpd.socket = ssl_context.wrap_socket(httpd.socket, server_side=True)
    
    print("\n✅ Serveur HTTPS démarré!")
    print("⚠️  Accédez via: https://192.168.1.69:8443/ ou https://localhost:8443/")
    print("💡 Acceptez le certificat auto-signé dans le navigateur")
    print("Appuyez sur Ctrl+C pour arrêter le serveur\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ Serveur arrêté")

