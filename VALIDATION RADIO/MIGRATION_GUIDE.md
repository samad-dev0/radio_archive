# Guide de Migration des Templates HTML

Ce guide explique comment migrer les autres templates pour utiliser la nouvelle structure statique.

## Étapes de Migration

### 1. Pour chaque template HTML

Suivez ces étapes pour migrer chaque fichier template:

#### Étape 1: Ajouter `{% load static %}` en haut
```html
{% load static %}
<!DOCTYPE html>
<html lang="fr">
```

#### Étape 2: Déplacer les styles `<style>` 
- Copiez tout le contenu entre `<style>` et `</style>`
- Créez ou mettez à jour un fichier CSS dans `static/css/[pagename].css`
- Remplacez la balise `<style>` par:
```html
<link rel="stylesheet" href="{% static 'css/[pagename].css' %}">
```

#### Étape 3: Déplacer les scripts `<script>`
- Copiez tout le contenu entre `<script>` et `</script>`
- Créez un fichier JS dans `static/js/[pagename].js`
- Remplacez la balise `<script>` (sauf Bootstrap) par:
```html
<script src="{% static 'js/[pagename].js' %}"></script>
```

### 2. Templates à migrer

Les templates suivants ont encore des styles et scripts embarqués:

- [ ] add_audio.html
- [ ] add_category.html
- [ ] add_user.html
- [ ] audio_detail.html
- [ ] audio_management.html
- [ ] categories.html
- [ ] category_detail.html
- [ ] category_management.html
- [ ] dashboard.html
- [ ] edit_audio.html
- [ ] edit_category.html
- [ ] edit_user.html
- [x] login.html (✓ Déjà migré)
- [ ] user_management.html

## Exemple Complet: Migration de dashboard.html

### Avant (avec styles embarqués):
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <title>Tableau de Bord</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        .dashboard-grid {
            display: grid;
            ...
        }
    </style>
</head>
<body>
    <!-- Contenu -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // Code JavaScript
    </script>
</body>
</html>
```

### Après (avec structure statique):
```html
{% load static %}
<!DOCTYPE html>
<html lang="fr">
<head>
    <title>Tableau de Bord</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/common.css' %}">
    <link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
</head>
<body>
    <!-- Contenu -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script src="{% static 'js/common.js' %}"></script>
    <script src="{% static 'js/dashboard.js' %}"></script>
</body>
</html>
```

## Styles Communs à Toujours Inclure

Tous les templates doivent inclure:
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/common.css' %}">
<script src="{% static 'js/common.js' %}"></script>
```

## Organisation des Fichiers CSS par Page

Pour chaque page, créez un fichier CSS distinct:

| Page | Fichier CSS |
|------|------------|
| login.html | login.css |
| dashboard.html | dashboard.css |
| add_audio.html | add-audio.css |
| edit_audio.html | edit-audio.css |
| audio_management.html | audio-management.css |
| audio_detail.html | audio-detail.css |
| add_user.html | add-user.css |
| edit_user.html | edit-user.css |
| user_management.html | user-management.css |
| add_category.html | add-category.css |
| edit_category.html | edit-category.css |
| category_management.html | category-management.css |
| categories.html | categories.css |
| category_detail.html | category-detail.css |

## Checklist de Migration

Pour chaque template:
- [ ] Ajouter `{% load static %}` au début
- [ ] Extraire le CSS dans `static/css/[pagename].css`
- [ ] Extraire le JS dans `static/js/[pagename].js`
- [ ] Inclure `{% static 'css/common.css' %}` pour les styles communs
- [ ] Inclure `{% static 'js/common.js' %}` pour les JS communs
- [ ] Inclure les fichiers CSS/JS spécifiques à la page
- [ ] Tester la page dans le navigateur
- [ ] Vérifier que tous les styles sont appliqués
- [ ] Vérifier que tous les JS fonctionnent

## Commandes Utiles

### Collecter les fichiers statiques (Production)
```bash
python manage.py collectstatic
```

### Tester en mode développement
Django servira automatiquement les fichiers statiques:
```bash
python manage.py runserver
```

## Avantages de cette Migration

1. ✅ Meilleure séparation des responsabilités
2. ✅ Styles et scripts réutilisables
3. ✅ Maintenance plus facile
4. ✅ Possibilité de minifier/compresser les fichiers
5. ✅ Meilleur caching des ressources
6. ✅ Structure plus propre et organisée

---

**Note**: Contactez l'équipe de développement si vous avez des questions sur la migration.
