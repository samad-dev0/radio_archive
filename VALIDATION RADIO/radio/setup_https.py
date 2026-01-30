"""
Script pour générer un certificat SSL auto-signé pour Django
Utilise Python sans dépendre d'OpenSSL
"""

import os
import subprocess
import sys
from pathlib import Path

def create_certificate():
    """Crée un certificat SSL auto-signé"""
    
    print("🔐 Génération d'un certificat SSL auto-signé...")
    
    # Chemin du dossier certs (au même niveau que setup_https.py)
    cert_dir = Path("certs")
    cert_dir.mkdir(parents=True, exist_ok=True)
    print(f"✅ Dossier créé: {cert_dir.absolute()}")
    
    key_file = cert_dir / "server.key"
    cert_file = cert_dir / "server.crt"
    
    if key_file.exists() and cert_file.exists():
        print("✅ Certificat existe déjà")
        return
    
    # Installer cryptography si nécessaire
    try:
        from cryptography import x509
        from cryptography.x509.oid import NameOID
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import serialization
        import datetime
    except ImportError:
        print("📦 Installation de cryptography...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "cryptography"])
        from cryptography import x509
        from cryptography.x509.oid import NameOID
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import serialization
        import datetime
    
    print("Génération du certificat (30 jours)...")
    
    # Générer la clé privée
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    
    # Créer le certificat
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, u"FR"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"State"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, u"City"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"Radio"),
        x509.NameAttribute(NameOID.COMMON_NAME, u"192.168.1.69"),
    ])
    
    cert = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        issuer
    ).public_key(
        private_key.public_key()
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.datetime.utcnow()
    ).not_valid_after(
        datetime.datetime.utcnow() + datetime.timedelta(days=30)
    ).add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName(u"192.168.1.69"),
            x509.DNSName(u"localhost"),
            x509.DNSName(u"127.0.0.1"),
        ]),
        critical=False,
    ).sign(private_key, hashes.SHA256(), default_backend())
    
    # Sauvegarder la clé privée
    with open(key_file, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))
    print(f"✅ Clé privée: {key_file}")
    
    # Sauvegarder le certificat
    with open(cert_file, "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))
    print(f"✅ Certificat: {cert_file}")

def install_django_sslserver():
    """Installe django-sslserver"""
    print("\n📦 Installation de django-sslserver...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "django-sslserver"])
    print("✅ django-sslserver installé")

def main():
    try:
        create_certificate()
        install_django_sslserver()
        
        print("\n" + "="*60)
        print("✅ Configuration HTTPS terminée!")
        print("="*60)
        print("\nPour lancer le serveur HTTPS, exécutez:")
        print("\nWindows:")
        print("  cd radio")
        print("  python manage.py runsslserver 0.0.0.0:8443 --certificate ../certs/server.crt --key ../certs/server.key")
        print("\nLinux/Mac:")
        print("  cd radio")
        print("  python manage.py runsslserver 0.0.0.0:8443 --certificate ../certs/server.crt --key ../certs/server.key")
        print("\nAccédez ensuite via:")
        print("  https://192.168.1.69:8443/archive/add_audio/")
        print("\n⚠️  Vous devrez accepter le certificat auto-signé dans le navigateur")
        print("="*60)
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
