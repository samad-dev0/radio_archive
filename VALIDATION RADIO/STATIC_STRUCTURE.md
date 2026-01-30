# Structure des Fichiers Statiques - Documentation

## 📁 Nouvelle Organisation du Projet

Le projet a été restructuré pour séparer les ressources statiques (CSS, JavaScript) des templates HTML, en suivant les bonnes pratiques Django.

### Structure Actuelle:

```
radio/
├── templates/               # HTML templates seulement
│   ├── login.html
│   ├── dashboard.html
│   ├── add_audio.html
│   ├── edit_audio.html
│   └── ... autres templates
│
├── static/                 # NOUVEAU - Ressources statiques
│   ├── css/               # Tous les fichiers CSS
│   │   ├── common.css                # Styles communs (sidebar, forms, etc.)
│   │   ├── login.css                 # Styles spécifiques à la page de login
│   │   ├── dashboard.css             # Styles du tableau de bord
│   │   ├── audio-management.css      # Styles pour la gestion audio
│   │   ├── user-management.css       # Styles pour la gestion des utilisateurs
│   │   └── category-management.css   # Styles pour la gestion des catégories
│   │
│   └── js/                # Tous les fichiers JavaScript
│       ├── common.js                 # JS commun (utilitaires globaux)
│       ├── login.js                  # JS pour la page de login
│       └── audio-management.js       # JS pour la gestion audio
│
├── media/                  # Fichiers uploadés (audio, images)
│   └── audio_files/
│
└── radio_archive/          # Configuration Django
    └── settings.py         # (configuré avec STATIC_ROOT et STATICFILES_DIRS)
```

## 🎨 Fichiers CSS

### common.css
Contient les styles communs à toutes les pages:
- Styles de la sidebar (navigation)
- Styles des formulaires (inputs, labels, boutons)
- Styles des en-têtes de page
- Styles des alertes
- Gradients et animations globales

### login.css
Styles spécifiques à la page de connexion:
- Container de login
- Animation des formes flottantes
- Styles du formulaire de login

### dashboard.css
Styles du tableau de bord:
- Grille de cartes statistiques
- Tableaux responsifs
- Styles des statistiques

### audio-management.css
Styles pour la gestion audio:
- Zone de téléchargement (drag & drop)
- Éditeur audio visuel
- Boutons de contrôle audio
- Sélecteur de microphone

### user-management.css
Styles pour la gestion des utilisateurs:
- Cartes d'utilisateurs
- Badges de statut
- Actions utilisateur

### category-management.css
Styles pour la gestion des catégories:
- Cartes de catégories
- Statistiques de catégories
- Actions de catégories

## 📜 Fichiers JavaScript

### common.js
Fonctionnalités JS communes:
- Gestion des liens de déconnexion
- Utilitaires globales

### login.js
Fonctionnalités de la page de login:
- Focus automatique sur le champ utilisateur
- Validation au clavier (touche Entrée)

### audio-management.js
Fonctionnalités de la gestion audio:
- Drag & drop pour les fichiers
- Affichage de l'aperçu
- Contrôles de l'éditeur audio
- Affichage du waveform (graphique audio)

## 🔧 Utilisation dans les Templates

Pour utiliser les fichiers statiques dans les templates, ajoutez à la tête du fichier:

```html
{% load static %}
```

Puis incluez les fichiers CSS et JS:

```html
<!-- CSS -->
<link rel="stylesheet" href="{% static 'css/common.css' %}">
<link rel="stylesheet" href="{% static 'css/login.css' %}">

<!-- JS -->
<script src="{% static 'js/common.js' %}"></script>
<script src="{% static 'js/login.js' %}"></script>
```

## ⚙️ Configuration Django

Les fichiers `settings.py` ont été configurés avec:

```python
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

## 📦 Collecte des Fichiers Statiques (Production)

Pour la production, exécutez:

```bash
python manage.py collectstatic
```

Cela copiera tous les fichiers statiques vers le dossier `staticfiles/`.

## ✅ Avantages de cette Structure

1. **Séparation des Responsabilités**: HTML, CSS et JS sont séparés
2. **Réutilisabilité**: Les styles communs sont définis une seule fois
3. **Maintenabilité**: Facile à trouver et modifier les styles
4. **Performance**: Les fichiers CSS et JS peuvent être minifiés et cachés
5. **Organisation**: Structure claire et cohérente
6. **Meilleure Gestion du Cache**: Les fichiers statiques peuvent être cachés longtemps
7. **SEO**: Meilleure séparation du contenu et de la présentation

## 🔄 Migration des Templates Existants

Lors de la migration d'autres templates, suivez ce pattern:

1. Extrayez les styles `<style>` dans un fichier CSS séparé
2. Extrayez les scripts `<script>` dans un fichier JS séparé
3. Ajoutez `{% load static %}` au début du template
4. Remplacez les chemins vers les fichiers statiques par `{% static 'chemin/fichier' %}`

### Exemple avant/après:

**Avant:**
```html
<head>
    <style>
        .my-class { color: red; }
    </style>
</head>
```

**Après:**
```html
{% load static %}
<head>
    <link rel="stylesheet" href="{% static 'css/my-file.css' %}">
</head>
```

---

**Dernière mise à jour:** Janvier 2026
