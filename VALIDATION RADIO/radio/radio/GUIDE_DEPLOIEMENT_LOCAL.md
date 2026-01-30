# GUIDE DE DÉPLOIEMENT LOCAL - RADIO ARCHIVE

## 📋 Table des matières
1. [Prérequis](#prérequis)
2. [Installation automatique](#installation-automatique)
3. [Installation manuelle](#installation-manuelle)
4. [Vérification](#vérification)
5. [Dépannage](#dépannage)

---

## 🔧 Prérequis

Avant de commencer, assurez-vous d'avoir:

- **Python 3.8+** installé
- **pip** (gestionnaire de paquets Python)
- **Git** (optionnel, mais recommandé)

### Vérifier l'installation:
```bash
python --version
pip --version
```

---

## ⚡ Installation automatique (RECOMMANDÉE)

### Sur Windows (PowerShell):

1. Ouvrez PowerShell en tant qu'administrateur
2. Naviguez vers le répertoire du projet:
```powershell
cd "s:\.APRES VERIFICATION\VALIDATION RADIO\radio\radio"
```

3. Exécutez le script de déploiement:
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
.\deploy_local.ps1
```

4. Le script va:
   - ✅ Installer les dépendances Python
   - ✅ Créer la base de données
   - ✅ Migrer les données
   - ✅ Collecter les fichiers statiques
   - ✅ Créer un superuser (administrateur)

### Sur Linux/Mac:

1. Ouvrez un terminal
2. Naviguez vers le répertoire du projet:
```bash
cd "s:/.APRES VERIFICATION/VALIDATION RADIO/radio/radio"
```

3. Rendez le script exécutable:
```bash
chmod +x deploy_local.sh
```

4. Exécutez le script:
```bash
./deploy_local.sh
```

---

## 🛠️ Installation manuelle

Si vous préférez une approche étape par étape:

### Étape 1: Installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 2: Créer la base de données

```bash
python manage.py makemigrations
python manage.py migrate
```

### Étape 3: Collecter les fichiers statiques

```bash
python manage.py collectstatic --noinput
```

### Étape 4: Créer un superuser (administrateur)

```bash
python manage.py createsuperuser
```

Vous serez invité à entrer:
- **Username**: votre nom d'utilisateur
- **Email**: votre adresse email
- **Password**: votre mot de passe

### Étape 5: Vérifier les répertoires

```bash
mkdir -p media/audio_files
```

---

## 🚀 Démarrage du serveur

Une fois l'installation terminée, démarrez le serveur:

```bash
python manage.py runserver
```

Vous devriez voir:
```
Starting development server at http://127.0.0.1:8000/
```

---

## 🌐 Accès à l'application

Après le démarrage du serveur:

| URL | Description |
|-----|-------------|
| http://localhost:8000 | 🏠 Page de connexion |
| http://localhost:8000/dashboard | 📊 Tableau de bord (après connexion) |
| http://localhost:8000/admin | 🔐 Interface d'administration Django |

---

## ✅ Vérification

### Vérifier que tout fonctionne:

1. **Login page**: Visitez http://localhost:8000
   - Vous devriez voir la page de connexion

2. **Connexion**: Utilisez les identifiants du superuser créé
   - Vous devriez arriver au tableau de bord

3. **Admin Panel**: Visitez http://localhost:8000/admin
   - Connectez-vous avec le superuser
   - Vous devriez voir l'interface d'administration

4. **Fonctionnalités disponibles**:
   - ✅ Gestion des utilisateurs
   - ✅ Gestion des catégories
   - ✅ Gestion des fichiers audio
   - ✅ Téléchargement et lecture des audios
   - ✅ Recherche et filtrage

---

## 🐛 Dépannage

### Problème: "ModuleNotFoundError: No module named 'django'"

**Solution**: Réinstallez les dépendances
```bash
pip install -r requirements.txt --upgrade
```

### Problème: "No such table: archive_audiofile"

**Solution**: Exécutez les migrations
```bash
python manage.py migrate
```

### Problème: Fichiers statiques non chargés (CSS/JS désactivé)

**Solution**: Collectez les fichiers statiques
```bash
python manage.py collectstatic --noinput
```

### Problème: Port 8000 déjà utilisé

**Solution**: Utilisez un autre port
```bash
python manage.py runserver 8001
```

Ensuite accédez à: http://localhost:8001

### Problème: "Permission denied" sur deploy_local.sh (Linux/Mac)

**Solution**: Changez les permissions
```bash
chmod +x deploy_local.sh
```

### Problème: Pas de superuser créé

**Solution**: Créez-le manuellement
```bash
python manage.py createsuperuser
```

---

## 📝 Variables d'environnement (Optionnel)

Vous pouvez créer un fichier `.env` pour les configurations sensibles:

```env
SECRET_KEY=votre-cle-secrete
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

---

## 🔒 Notes de sécurité

⚠️ **IMPORTANT**: La configuration actuelle est pour le développement local uniquement!

Pour la production:
- Changez `DEBUG = False` dans settings.py
- Utilisez une clé secrète sécurisée
- Configurez `ALLOWED_HOSTS` correctement
- Utilisez une vraie base de données (PostgreSQL, MySQL)
- Utilisez un serveur Web (Nginx, Apache)

---

## 📞 Support

Si vous rencontrez des problèmes:

1. Vérifiez que vous utilisez Python 3.8+
2. Assurez-vous d'être dans le bon répertoire
3. Réinstallez les dépendances: `pip install -r requirements.txt --upgrade`
4. Supprimez la base de données et réinstallez: `del db.sqlite3` puis relancez le script

---

**✅ Déploiement terminé!**

Votre application Radio Archive est prête à fonctionner localement.
