# ✅ Guide Complet: Réparer l'Enregistrement Audio et Fonctionnalités

## 🚀 État Actuel (Vérification Complétée)

**Serveur Django**: ✅ En cours d'exécution sur http://127.0.0.1:8000/

```
Django version 5.2.5
Database: SQLite3 (db.sqlite3)
Migrations: À jour
Fichiers statiques: 137 fichiers collectés
```

---

## 🔧 Procédure de Correction Complète

### **ÉTAPE 1: Vérifier/Créer un Super-utilisateur**

```powershell
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio"

# Créer un superuser (si n'existe pas)
python manage.py createsuperuser
# Username: admin
# Email: admin@radio.local
# Password: (votre mot de passe fort)
```

**Pourquoi?** Seuls les **superusers** peuvent uploader des fichiers audio.

---

### **ÉTAPE 2: Tester l'Upload Fonctionnel**

1. **Accéder à l'application**:
   - URL: http://127.0.0.1:8000/
   - Se connecter avec les identifiants superuser

2. **Accéder à l'upload**:
   - Menu → Gestion Audio → Ajouter Audio
   - Ou accès direct: http://127.0.0.1:8000/audio/add/

3. **Remplir le formulaire**:
   ```
   - Catégorie: [sélectionner ou en créer une]
   - Numéro Bande: 001
   - Numéro Enregistrement: 001
   - Titre: Test Audio
   - Producteur: Test
   - Date d'Enregistrement: 2026-01-06
   - Durée: 00:02:30
   - Vitesse: 33 RPM
   - Date de Diffusion: 2026-01-06
   - Fichier: [sélectionner un fichier audio .mp3, .wav, .ogg]
   ```

4. **Vérifier le fichier**:
   - Fichier compressé en ZIP sauvegardé dans:
     ```
     media/audio_files/[nom_du_fichier].zip
     ```

---

### **ÉTAPE 3: Permissions du Dossier Media**

Si vous avez une erreur de permission, exécutez:

```powershell
# En tant qu'Administrateur
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio\media"

# Donner tous les droits (lecture/écriture) au dossier
icacls . /grant:r "$env:USERNAME:(OI)(CI)F" /T

# Vérifier les permissions
icacls .
```

---

### **ÉTAPE 4: Réinitialiser la Base de Données (si problèmes)**

⚠️ **ATTENTION: Cela supprimera toutes les données!**

```powershell
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio"

# 1. Supprimer les migrations générées
Remove-Item archive\migrations\000*_*.py -Force

# 2. Recréer la base de données
Remove-Item db.sqlite3 -Force

# 3. Créer les migrations
python manage.py makemigrations

# 4. Appliquer les migrations
python manage.py migrate

# 5. Créer un nouveau superuser
python manage.py createsuperuser

# 6. Redémarrer le serveur
python manage.py runserver
```

---

## 🔍 Diagnostic: Pourquoi les fonctionnalités ne marchent pas?

### **Cause 1: Utilisateur n'est pas Superuser**
```python
# Vérification dans la vue add_audio (views.py, ligne 147):
if not request.user.is_superuser:
    return redirect('dashboard')
```

**Solution**: Se connecter avec un **compte administrateur**

---

### **Cause 2: Dossier `media/audio_files/` n'existe pas**
```
❌ media/
❌ media/audio_files/
```

**Solution**:
```powershell
# Créer la structure
New-Item -ItemType Directory -Path "media\audio_files" -Force
```

---

### **Cause 3: Fichiers statiques manquants**

**Solution**:
```powershell
python manage.py collectstatic --noinput
```

---

### **Cause 4: Port 8000 occupé**

**Symptôme**: `Address already in use`

**Solution**:
```powershell
# Option 1: Utiliser un autre port
python manage.py runserver 8001

# Option 2: Tuer les processus Python
Get-Process python | Stop-Process -Force
```

---

## 📊 Flux Complet: Télécharger → Stocker → Télécharger

```
┌─────────────────────────────────────────────────────────┐
│ 1. UPLOAD (Envoi du fichier)                           │
├─────────────────────────────────────────────────────────┤
│ a) Utilisateur accède /audio/add/                       │
│ b) Remplit le formulaire + sélectionne un fichier      │
│ c) POST vers add_audio (views.py)                       │
│ d) Vérifie: user.is_superuser = True                    │
│ e) Appelle compress_upload() → ZIP compression          │
│ f) Sauvegarde dans: media/audio_files/[nom].zip        │
│ g) Crée entrée AudioFile en BD (models.py)             │
│ h) Redirige vers audio_management                       │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 2. STOCKAGE (Base de données)                          │
├─────────────────────────────────────────────────────────┤
│ AudioFile:                                              │
│ - id: 1                                                 │
│ - title: "Test Audio"                                   │
│ - file: "audio_files/test.mp3.zip"                      │
│ - uploaded_by: (User: admin)                            │
│ - uploaded_at: 2026-01-06 11:45:29                      │
│ - speed: "33 RPM"                                       │
│ - duration: 0:02:30                                     │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 3. DOWNLOAD (Récupération)                             │
├─────────────────────────────────────────────────────────┤
│ a) Utilisateur clique sur "Télécharger"               │
│ b) GET /audio/download/1/                              │
│ c) download_audio() cherche AudioFile(id=1)             │
│ d) Appelle decompress_file() → décompresse le ZIP       │
│ e) Retourne le fichier original (test.mp3)             │
│ f) Navigateur télécharge: test.mp3                     │
└─────────────────────────────────────────────────────────┘
```

---

## ✨ Checklist Finale

- [ ] Superuser créé et connecté
- [ ] Dossier `media/audio_files/` existe
- [ ] Permissions d'écriture sur le dossier media
- [ ] Fichiers statiques collectés (137 fichiers)
- [ ] Serveur Django en cours d'exécution
- [ ] Accès à http://127.0.0.1:8000/ ✅
- [ ] Upload d'un fichier test réussi
- [ ] Fichier .zip créé dans media/audio_files/
- [ ] Téléchargement du fichier fonctionne
- [ ] Base de données contient l'AudioFile

---

## 🐛 Troubleshooting

| Erreur | Cause | Solution |
|--------|-------|----------|
| `Invalid block tag 'static'` | `{% load static %}` manquant | ✅ Déjà corrigé |
| `Permission denied media/` | Droits d'accès insuffisants | `icacls . /grant:r` |
| `Address already in use` | Port 8000 occupé | `runserver 8001` |
| `No such table: archive_audiofile` | Migrations non appliquées | `migrate` |
| Upload silencieux (rien ne se passe) | Utilisateur non superuser | Utiliser compte admin |
| Fichier introuvable après upload | Dossier media/audio_files inexistant | Créer le dossier |

---

## 🎯 Commandes Essentielles

```powershell
# Naviguer au projet
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio"

# Créer superuser
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver

# Collecter les fichiers statiques
python manage.py collectstatic --noinput

# Voir les logs
python manage.py runserver --verbosity 2

# Shell Django (tester les modèles)
python manage.py shell
```

---

## 📞 Besoin d'aide?

1. **Vérifier les logs**: Regarder la sortie du serveur (`runserver`)
2. **Admin Django**: http://127.0.0.1:8000/admin/
3. **Base de données**: Vérifier dans db.sqlite3 avec SQLite Browser
4. **Fichiers**: Vérifier media/ et staticfiles/

