# Configuration d'optimisation pour déploiement local
# Ce fichier contient les configurations recommandées pour éviter les problèmes

# === PROBLÈMES COURANTS ET SOLUTIONS ===

## 1. SERVEUR ACCESSIBLE PAR 0.0.0.0:8000
# PROBLÈME: Certaines fonctionnalités ne fonctionnent pas quand accédé via 0.0.0.0:8000
# SOLUTION: C'est normal - accédez toujours via 127.0.0.1:8000 ou localhost:8000

# Pour démarrer le serveur correctement:
# CORRECT:   python manage.py runserver 127.0.0.1:8000
# INCORRECT: python manage.py runserver 0.0.0.0:8000

## 2. FICHIERS STATIQUES NON CHARGÉS
# Si le CSS/JS n'apparaît pas:
# 1. python manage.py collectstatic --noinput
# 2. Vider le cache du navigateur (Ctrl+Shift+Delete)
# 3. Redémarrer le serveur

## 3. FICHIERS AUDIO/MÉDIAS NON AFFICHÉS
# Si les audios ne se chargent pas:
# 1. S'assurer que le dossier media/ existe
# 2. Vérifier que le fichier audio existe dans media/audio_files/
# 3. Vérifier que DEBUG=True dans settings.py

## 4. PROBLÈMES DE FETCH/AJAX
# Les requêtes fetch() et AJAX fonctionnent mieux avec:
# - URLs relatives (sans domaine)
# - mode: 'cors' et credentials: 'same-origin'
# - Vérifier la console du navigateur pour les erreurs

## 5. BASE DE DONNÉES NON SYNCHRONISÉE
# Si vous avez des erreurs de migration:
python manage.py migrate

## 6. PERMISSIONS DENIED
# Si vous avez des erreurs de permission:
# 1. Vérifier que le superuser a les permissions
# 2. Vérifier que @login_required et if request.user.is_superuser sont en place

# === COMMANDES UTILES ===

# Démarrer le serveur (CORRECT):
python manage.py runserver 127.0.0.1:8000

# Nettoyer les fichiers statiques et regénérer:
python manage.py collectstatic --clear --noinput

# Créer les migrations:
python manage.py makemigrations

# Appliquer les migrations:
python manage.py migrate

# Créer un superuser:
python manage.py createsuperuser

# Vider le cache:
python manage.py clear_cache

# === DIAGNOSTIQUE ===

# Vérifier les erreurs de templates:
# Ouvrir http://localhost:8000 et regarder la console du navigateur

# Vérifier les erreurs du serveur:
# Regarder la console du terminal où le serveur s'exécute

# Vérifier les fichiers statiques:
# Ouvrir http://localhost:8000/static/css/common.css
# Ouvrir http://localhost:8000/static/js/common.js

# Vérifier les médias:
# Ouvrir http://localhost:8000/media/audio_files/[nom_fichier]
