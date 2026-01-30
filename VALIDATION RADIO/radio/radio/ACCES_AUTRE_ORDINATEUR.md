# ACCÈS DEPUIS UN AUTRE ORDINATEUR

## 🌐 Configuration complète pour accès réseau

### Étape 1: Obtenir l'adresse IP de votre machine

**Sur Windows (PowerShell)**:
```powershell
ipconfig
```

Cherchez la ligne "Adresse IPv4" sous "Carte réseau Wi-Fi" ou "Carte Ethernet"
Exemple: `192.168.137.226`

**Sur Linux/Mac**:
```bash
hostname -I  # Linux
ifconfig     # Mac
```

### Étape 2: Vérifier que les fichiers statiques sont collectés

```bash
python manage.py collectstatic --clear --noinput
```

### Étape 3: Démarrer le serveur sur 0.0.0.0:8000

```bash
python manage.py runserver 0.0.0.0:8000
```

**Important**: 
- Ne fermez PAS cette fenêtre terminal!
- Le serveur doit rester actif

### Étape 4: Depuis un autre ordinateur (sur le même réseau)

Ouvrez un navigateur et allez à:

```
http://192.168.137.226:8000
```

Remplacez `192.168.137.226` par votre vraie adresse IP!

---

## ✅ Checklist:

- [ ] Les deux ordinateurs sont sur le même réseau WiFi ou Ethernet
- [ ] Vous avez noté l'adresse IP (ex: 192.168.x.x)
- [ ] Le serveur s'exécute avec `python manage.py runserver 0.0.0.0:8000`
- [ ] Les fichiers statiques ont été collectés
- [ ] Vous accédez à `http://192.168.137.226:8000` (avec la VRAIE IP)

---

## 🔧 Dépannage

### "Impossible de se connecter"

**Vérifier le pare-feu Windows**:
1. Ouvrez "Pare-feu Windows Defender"
2. Cliquez "Autoriser une app via le pare-feu"
3. Assurez-vous que Python est autorisé

**Ou exécutez en PowerShell admin**:
```powershell
netsh advfirewall firewall add rule name="Django Port 8000" dir=in action=allow protocol=tcp localport=8000
```

### "Accès refusé" ou "Erreur 403"

- Assurez-vous que ALLOWED_HOSTS inclut votre IP
- Redémarrez le serveur après modification de settings.py

### "Fichiers CSS/JS manquants"

```bash
# Recollectez les statiques
python manage.py collectstatic --clear --noinput

# Redémarrez le serveur
python manage.py runserver 0.0.0.0:8000

# Dans le navigateur: Ctrl+Shift+Delete pour vider le cache
```

---

## 📝 Exemple complet

**Machine A (votre serveur)** - IP: `192.168.137.226`
```powershell
cd "S:\VALIDATION RADIO\radio\radio"
python manage.py collectstatic --clear --noinput
python manage.py runserver 0.0.0.0:8000
```

**Machine B (un autre ordinateur sur le réseau)**
- Ouvrez navigateur
- Allez à: `http://192.168.137.226:8000`
- Vous devriez voir la page de connexion! ✅

---

## ⚠️ Important

- **Port 8000 doit être ouvert** (pas bloqué par pare-feu)
- **Les deux machines sur le même réseau** (même WiFi ou Ethernet)
- **Ne pas fermer le terminal du serveur** pendant qu'on y accède
- **C'est seulement pour le développement local**, pas la production

---

**Voilà! Les autres ordinateurs peuvent maintenant accéder à votre application! 🎉**
