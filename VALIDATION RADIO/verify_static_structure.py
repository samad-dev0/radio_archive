#!/usr/bin/env python
"""
Script de vérification de la structure statique Django
Valide que tous les fichiers CSS et JS sont présents et correctement configurés
"""

import os
import sys
from pathlib import Path

def check_static_structure():
    """Vérifier la structure des fichiers statiques"""
    
    print("\n" + "="*80)
    print("🔍 VÉRIFICATION DE LA STRUCTURE STATIQUE")
    print("="*80 + "\n")
    
    # Chemin de base
    base_dir = Path(__file__).parent / "radio" / "radio"
    
    # Vérifications
    checks = {
        "Dossier static": base_dir / "static",
        "Dossier static/css": base_dir / "static" / "css",
        "Dossier static/js": base_dir / "static" / "js",
    }
    
    # Fichiers CSS attendus
    css_files = {
        "common.css": base_dir / "static" / "css" / "common.css",
        "login.css": base_dir / "static" / "css" / "login.css",
        "dashboard.css": base_dir / "static" / "css" / "dashboard.css",
        "audio-management.css": base_dir / "static" / "css" / "audio-management.css",
        "user-management.css": base_dir / "static" / "css" / "user-management.css",
        "category-management.css": base_dir / "static" / "css" / "category-management.css",
    }
    
    # Fichiers JS attendus
    js_files = {
        "common.js": base_dir / "static" / "js" / "common.js",
        "login.js": base_dir / "static" / "js" / "login.js",
        "audio-management.js": base_dir / "static" / "js" / "audio-management.js",
    }
    
    # Vérifier les dossiers
    print("📁 Vérification des dossiers:")
    all_ok = True
    for name, path in checks.items():
        if path.exists():
            print(f"  ✓ {name}")
        else:
            print(f"  ✗ {name} - MANQUANT!")
            all_ok = False
    
    # Vérifier les fichiers CSS
    print("\n📄 Vérification des fichiers CSS:")
    for name, path in css_files.items():
        if path.exists():
            size = path.stat().st_size
            print(f"  ✓ {name} ({size} bytes)")
        else:
            print(f"  ✗ {name} - MANQUANT!")
            all_ok = False
    
    # Vérifier les fichiers JS
    print("\n📄 Vérification des fichiers JavaScript:")
    for name, path in js_files.items():
        if path.exists():
            size = path.stat().st_size
            print(f"  ✓ {name} ({size} bytes)")
        else:
            print(f"  ✗ {name} - MANQUANT!")
            all_ok = False
    
    # Vérifier settings.py
    print("\n⚙️  Vérification de settings.py:")
    settings_file = base_dir / "radio_archive" / "settings.py"
    if settings_file.exists():
        with open(settings_file, 'r') as f:
            content = f.read()
            
        checks_settings = {
            "STATIC_URL = '/static/'": "STATIC_URL = '/static/'" in content,
            "STATICFILES_DIRS": "STATICFILES_DIRS" in content,
            "STATIC_ROOT": "STATIC_ROOT" in content,
        }
        
        for check, result in checks_settings.items():
            if result:
                print(f"  ✓ {check}")
            else:
                print(f"  ✗ {check} - NON TROUVÉ!")
                all_ok = False
    else:
        print("  ✗ settings.py - MANQUANT!")
        all_ok = False
    
    # Vérifier login.html
    print("\n📝 Vérification des templates:")
    login_file = base_dir / "templates" / "login.html"
    if login_file.exists():
        with open(login_file, 'r') as f:
            content = f.read()
        
        checks_template = {
            "{% load static %}": "{% load static %}" in content,
            "{% static 'css/login.css' %}": "{% static 'css/login.css' %}" in content,
            "{% static 'js/login.js' %}": "{% static 'js/login.js' %}" in content,
        }
        
        for check, result in checks_template.items():
            if result:
                print(f"  ✓ login.html utilise {check}")
            else:
                print(f"  ✗ login.html ne utilise pas {check}")
                all_ok = False
    else:
        print("  ✗ login.html - MANQUANT!")
        all_ok = False
    
    # Résumé final
    print("\n" + "="*80)
    if all_ok:
        print("✅ TOUS LES FICHIERS SONT PRÉSENTS ET CONFIGURÉS CORRECTEMENT!")
    else:
        print("⚠️  CERTAINS FICHIERS MANQUENT OU SONT MAL CONFIGURÉS")
    print("="*80 + "\n")
    
    return all_ok


if __name__ == "__main__":
    success = check_static_structure()
    sys.exit(0 if success else 1)
