# 🔍 Diagnostic: Problèmes d'Enregistrement Audio et Fonctionnalités

## ✅ Ce qui est BIEN configuré:
1. ✓ `settings.py`: `MEDIA_URL` et `MEDIA_ROOT` correctement définis
2. ✓ `urls.py`: Routes média servies via `static()`
3. ✓ Formulaire `add_audio.html`: `enctype="multipart/form-data"` présent
4. ✓ `AudioFileForm`: Tous les champs nécessaires
5. ✓ Vues: `add_audio`, `edit_audio`, `download_audio` existent
6. ✓ Compression/décompression ZIP implémentée
7. ✓ Dossier `media/audio_files/` existe

## ⚠️ Problèmes Potentiels et SOLUTIONS:

### **Problème 1: Permissions du dossier `media/`**
**Symptôme**: Erreur "Permission denied" lors de l'upload

**Solution**:
```powershell
# Dans PowerShell (en admin)
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio\media"
icacls . /grant:r "Users:(OI)(CI)F" /T
```

### **Problème 2: Base de données non migée**
**Symptôme**: Modèles existent mais tables manquantes

**Solution**:
```powershell
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio"
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### **Problème 3: Fichiers STATIC non compilés**
**Symptôme**: Images/CSS/JS ne chargent pas

**Solution**:
```powershell
cd "S:\APRES VERIFICATION\VALIDATION RADIO\radio\radio"
python manage.py collectstatic --noinput
```

### **Problème 4: DEBUG à FALSE sans STATIC_ROOT**
**Symptôme**: En production, aucun fichier statique servi

**Solution** (pour développement):
- Garder `DEBUG = True` OU
- Configurer un serveur web (Apache/Nginx) pour les fichiers statiques

### **Problème 5: Port 8000 déjà utilisé**
**Symptôme**: "Address already in use"

**Solution**:
```powershell
# Tuer tous les processus Python
Get-Process python | Stop-Process -Force

# Redémarrer le serveur
python manage.py runserver 8001
```

### **Problème 6: Utilisateur sans permissions**
**Symptôme**: Redirection vers dashboard au lieu de uploader

**Solution**: Seuls les **superusers** peuvent uploader
```python
# Dans admin:
# 1. Créer un superuser
python manage.py createsuperuser

# 2. Se connecter avec ces identifiants
```

## 🔧 Checklist de Déploiement Local:

```bash
# 1. Nettoyer les anciens fichiers
rm -r media/audio_files/*

# 2. Migrations de BD
python manage.py makemigrations
python manage.py migrate

# 3. Créer super-utilisateur
python manage.py createsuperuser

# 4. Collecter les fichiers statiques
python manage.py collectstatic --noinput

# 5. Tester l'upload
# - Se connecter avec superuser
# - Aller à /audio/add/
# - Uploader un fichier audio
# - Vérifier media/audio_files/

# 6. Lancer le serveur
python manage.py runserver
```

## 📊 Flux de données d'un upload:

```
1. Utilisateur accède /audio/add/
2. Vérifie: @login_required + is_superuser
3. Upload fichier via form multipart
4. Appelle compress_upload() → ZIP
5. Sauvegarde dans media/audio_files/
6. Crée entrée AudioFile en BD
7. Redirige vers audio_management
```

## 🐛 Comment tester si ça marche:

1. **Télécharger un fichier**:
   - Aller à http://127.0.0.1:8000/audio/add/
   - Remplir le formulaire et uploader

2. **Vérifier le fichier sauvegardé**:
   - Vérifier: `media/audio_files/` contient un fichier .zip

3. **Télécharger le fichier**:
   - Cliquer sur "Télécharger" dans audio_management
   - Vérifier que le fichier se décompresse correctement

4. **Vérifier la BD**:
   - Admin: http://127.0.0.1:8000/admin/
   - Voir les AudioFile créés

## ✨ Recommandations:

1. **En développement** (DEBUG=True):
   - Django sert les fichiers statiques et média automatiquement
   - ✓ Configuration actuelle est OK

2. **En production** (DEBUG=False):
   - Utiliser un serveur web (Nginx/Apache) pour les fichiers statiques
   - Ajouter `STATIC_ROOT` et `collectstatic`
   - Configurer les permissions

3. **Sécurité**:
   - Valider les types MIME autorisés
   - Ajouter des limites de taille
   - Utiliser une clé secrète forte (SECRET_KEY)
