#!/usr/bin/env python3
import os

# Liste de tous les fichiers HTML à traiter
files = [
    "radio/templates/user_management.html",
    "radio/templates/login.html",
    "radio/templates/edit_user.html",
    "radio/templates/edit_category.html",
    "radio/templates/edit_audio.html",
    "radio/templates/dashboard.html",
    "radio/templates/category_management.html",
    "radio/templates/category_detail.html",
    "radio/templates/categories.html",
    "radio/templates/audio_management.html",
    "radio/templates/audio_detail.html",
    "radio/templates/add_user.html",
    "radio/templates/add_category.html"
]

# Remplacement pour rendre le sidebar fixe
sidebar_replacement = """        .sidebar {
            background: linear-gradient(180deg, #ffffff 0%, #f8f9ff 100%);
            min-height: 100vh;
            padding: 1.5rem;
            box-shadow: 2px 0 15px rgba(40, 167, 69, 0.1);
            border-right: 1px solid rgba(40, 167, 69, 0.1);
            position: fixed;
            left: 0;
            top: 0;
            height: 100vh;
            overflow-y: auto;
            z-index: 1000;
        }"""

sidebar_old = """        .sidebar {
            background: linear-gradient(180deg, #ffffff 0%, #f8f9ff 100%);
            min-height: 100vh;
            padding: 1.5rem;
            box-shadow: 2px 0 15px rgba(40, 167, 69, 0.1);
            border-right: 1px solid rgba(40, 167, 69, 0.1);
        }"""

main_content_replacement = """        .main-content {
            padding: 2rem;
            margin-left: 25%;
        }"""

main_content_old = """        .main-content {
            padding: 2rem;
        }"""

for file_path in files:
    if os.path.exists(file_path):
        print(f"Traitement: {file_path}")
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remplacer le style du sidebar
        if sidebar_old in content:
            content = content.replace(sidebar_old, sidebar_replacement)
            print("  ✓ Sidebar fixe appliqué")
        
        # Remplacer le style du main-content
        if main_content_old in content:
            content = content.replace(main_content_old, main_content_replacement)
            print("  ✓ Margin-left ajouté au main-content")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ {os.path.basename(file_path)} - OK")
    else:
        print(f"✗ {file_path} - FICHIER NON TROUVÉ")

print("\n✓ Tous les fichiers ont été traités!")
