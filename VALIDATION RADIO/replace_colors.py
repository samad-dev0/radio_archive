#!/usr/bin/env python3
import os
import glob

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
    "radio/templates/add_category.html",
    "radio/templates/add_audio.html"
]

# Remplacements à effectuer
replacements = [
    ("#667eea", "#28a745"),
    ("#764ba2", "#1e7e34"),
    ("rgba(102, 126, 234,", "rgba(40, 167, 69,"),
    ("rgba(118, 75, 162,", "rgba(30, 126, 52,"),
]

for file_path in files:
    if os.path.exists(file_path):
        print(f"Traitement: {file_path}")
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for old, new in replacements:
            content = content.replace(old, new)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ {os.path.basename(file_path)} - OK")
    else:
        print(f"✗ {file_path} - FICHIER NON TROUVÉ")

print("\n✓ Tous les fichiers ont été traités!")
