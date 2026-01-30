# ACCÈS EN RÉSEAU LOCAL - Radio Archive

## 🌐 Accès depuis d'autres ordinateurs sur le réseau

Votre adresse IP locale est: **192.168.137.226**

### ✅ Démarrage du serveur

**Option 1: Avec PowerShell (Windows)**
```powershell
.\start_server_network.ps1
```

**Option 2: Avec le fichier batch (Windows)**
```cmd
start_server_network.bat
```

**Option 3: Avec le terminal (Linux/Mac)**
```bash
chmod +x start_server_network.sh
./start_server_network.sh
```

**Option 4: Commande manuelle**
```bash
python manage.py runserver 0.0.0.0:8000
```

---

## 🖥️ Accès à l'application

Une fois le serveur démarré, vous pouvez accéder à l'application depuis:

### Depuis cette machine:
- **Application**: http://127.0.0.1:8000
- **Admin**: http://127.0.0.1:8000/admin
- **Localhost**: http://localhost:8000

### Depuis d'autres ordinateurs sur le réseau:
- **Application**: http://192.168.137.226:8000
- **Admin**: http://192.168.137.226:8000/admin

---

## 🔍 Comment trouver votre IP locale

### Sur Windows:
1. Ouvrez PowerShell
2. Exécutez: `ipconfig`
3. Cherchez "Adresse IPv4" sous la section de votre connexion réseau
4. Elle commence généralement par 192.168.x.x ou 10.x.x.x

### Sur Linux/Mac:
```bash
hostname -I  # Linux
ifconfig     # Mac
```

---

## ⚠️ Important

1. **Les deux ordinateurs doivent être sur le même réseau** (WiFi ou Ethernet)
2. **Le port 8000 ne doit pas être bloqué** par le pare-feu
3. **Les fichiers statiques doivent être collectés** avant accès réseau:
   ```bash
   python manage.py collectstatic --noinput
   ```

---

## 🔧 Dépannage

### "Impossible de se connecter"
- Vérifier que le serveur s'exécute sur la bonne machine
- Vérifier que l'adresse IP est correcte
- Vérifier que le port 8000 n'est pas bloqué par le pare-feu

### "Fichiers CSS/JS manquants"
```bash
python manage.py collectstatic --noinput
```
Puis rafraîchir le navigateur (Ctrl+F5)

### "Les images/audios ne s'affichent pas"
- Vérifier que les fichiers existent dans `media/` et `static/`
- Vérifier que `DEBUG = True` dans settings.py

### "Erreur 403 Forbidden"
- Vérifier que `ALLOWED_HOSTS = ['*']` dans settings.py
- Redémarrer le serveur

---

## 🛡️ Sécurité

⚠️ **ATTENTION**: Cette configuration est **UNIQUEMENT pour le développement local**!

Pour la production, vous devez:
- Utiliser `DEBUG = False`
- Configurer un serveur WSGI (Gunicorn, uWSGI, etc.)
- Utiliser HTTPS
- Configurer `ALLOWED_HOSTS` correctement
- Utiliser un reverse proxy (Nginx, Apache, etc.)

---

## 📝 Exemple d'accès réseau complet

**Scenario**: Vous êtes sur la machine A (IP: 192.168.137.226) et vous voulez accéder depuis la machine B

**Étape 1**: Sur la machine A
```bash
cd "S:\.APRES VERIFICATION\VALIDATION RADIO\radio\radio"
python manage.py runserver 0.0.0.0:8000
```

**Étape 2**: Sur la machine B
Ouvrez votre navigateur et allez à:
```
http://192.168.137.226:8000
```

**Étape 3**: Connectez-vous
Utilisez le superuser créé lors de l'installation

---

Votre application est maintenant accessible sur le réseau local! 🎉
