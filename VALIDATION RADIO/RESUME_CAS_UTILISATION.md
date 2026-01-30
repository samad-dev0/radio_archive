# 📊 Récapitulatif des Cas d'Utilisation

## Vue d'Ensemble Comparative

Ce document récapitule les trois diagrammes de cas d'utilisation créés pour le système de gestion d'archives audio d'une station radio.

---

## 📁 Fichiers Créés

### 1. **DIAGRAMME_SYSTEM_GLOBAL.md**
   Diagramme complet du système avec tous les acteurs
   - Vue d'ensemble générale
   - Tous les cas d'utilisation
   - Permissions par rôle
   - Flux généraux

### 2. **DIAGRAMME_ADMIN.md**
   Diagramme détaillé des fonctionnalités administrateur
   - Tableau de bord et statistiques
   - Gestion complète des utilisateurs
   - Gestion complète des catégories
   - Gestion complète des audios
   - Compression et décompression de fichiers
   - Flux de sécurité

### 3. **DIAGRAMME_JOURNALISTE.md**
   Diagramme détaillé des fonctionnalités journaliste/producteur
   - Consultation d'archives
   - Lecture audio en streaming
   - Téléchargement avec décompression
   - Gestion de playlists personnelles
   - Gestion de favoris
   - Profil personnel

---

## 👥 Les Trois Acteurs Principaux

### 1️⃣ **👤 Utilisateur Non Authentifié**
**Accès:** Limité à la page de connexion
- ✅ Se connecter (si compte valide)
- ❌ Accéder à aucune autre fonctionnalité

---

### 2️⃣ **👨‍💼 Administrateur** (is_superuser = true)

#### Cas d'Utilisation Clés:
- **Dashboard** (7 cas)
  - Voir tableau de bord avec statistiques
  - Voir activités récentes
  - Voir statistiques système

- **Gestion Utilisateurs** (6 cas)
  - Lister tous utilisateurs
  - Ajouter nouvel utilisateur
  - Modifier utilisateur
  - Supprimer utilisateur
  - Attribuer rôles (Admin/Journaliste)
  - Réinitialiser mot de passe

- **Gestion Catégories** (4 cas)
  - Lister catégories
  - Ajouter catégorie
  - Modifier catégorie
  - Supprimer catégorie

- **Gestion Audio** (9 cas)
  - Lister tous audios
  - Ajouter audio (+ upload + compression)
  - Modifier audio
  - Supprimer audio
  - Voir métadonnées
  - Modifier métadonnées
  - Uploader fichier
  - Compresser fichier (auto)

- **Navigation** (1 cas)
  - Se déconnecter

#### Permissions:
| Fonction | Autorisé |
|----------|----------|
| Toutes les fonctions de gestion | ✅ |
| Voir statistiques | ✅ |
| Accès réservé admin only | ✅ |

---

### 3️⃣ **📰 Journaliste/Producteur** (is_superuser = false)

#### Cas d'Utilisation Clés:
- **Authentification** (2 cas)
  - Se connecter
  - Se déconnecter

- **Parcourir Archives** (3 cas)
  - Consulter catégories
  - Voir détails catégorie
  - Rechercher audio (futur)

- **Consulter Contenu Audio** (4 cas)
  - Voir liste audios
  - Consulter détails audio
  - Écouter audio en streaming
  - Voir métadonnées

- **Télécharger Contenu** (2 cas)
  - Télécharger fichier audio
  - Décompression automatique

- **Organiser Contenu Personnel** (4 cas)
  - Créer playlist
  - Ajouter audio à playlist
  - Retirer de playlist
  - Gérer playlists

- **Marquer Favoris** (3 cas)
  - Ajouter aux favoris
  - Retirer des favoris
  - Voir mes favoris

- **Gestion Profil** (2 cas)
  - Voir profil
  - Modifier préférences

#### Permissions:
| Fonction | Autorisé |
|----------|----------|
| Lire archives | ✅ |
| Télécharger | ✅ |
| Playlists personnelles | ✅ |
| Favoris personnels | ✅ |
| Gestion utilisateurs | ❌ |
| Gestion catégories | ❌ |
| Gestion audios | ❌ |

---

## 📊 Statistiques des Cas d'Utilisation

### Par Diagramme:
| Diagramme | Cas Total | Admin | Journaliste |
|-----------|-----------|-------|------------|
| **Système Global** | 24 | 18 | 6 |
| **Admin Détaillé** | 23 | 23 | 0 |
| **Journaliste Détaillé** | 24 | 0 | 24 |

### Cas Communs:
- ✅ Authentification (Login) - 1 cas
- ✅ Déconnexion - 1 cas
- ✅ Consultation archives - 2 cas

### Cas Exclusifs Admin:
- **Gestion Utilisateurs:** 6 cas
- **Gestion Catégories:** 4 cas
- **Gestion Audios:** 9 cas
- **Dashboard/Stats:** 7 cas
- **Total:** 26 cas

### Cas Exclusifs Journaliste:
- **Playlists:** 4 cas
- **Favoris:** 3 cas
- **Profil:** 2 cas
- **Consultation avancée:** 4 cas
- **Total:** 13 cas

---

## 🔐 Flux de Sécurité

### Authentication Flow:
```
1. Accès page login
2. Entrer credentials (username/password)
3. Validation en base de données
4. Vérifier is_superuser
5. Redirection vers:
   - Admin → Dashboard
   - Journaliste → Catégories
6. Token de session créé
```

### Authorization Checks:
```
@login_required
↓
if request.user.is_superuser:
    Admin functions
else:
    Journaliste functions
```

### Protection des Routes:
```
Chaque vue admin vérifie:
- User authentifié ✅
- is_superuser = true ✅
- Resource ownership (si applicable) ✅
```

---

## 📈 Comparaison Visuelle

### Diagramme Admin vs Journaliste:

```
ADMIN (18 cas d'utilisation)                JOURNALISTE (6 cas)
├─ Dashboard & Stats (7)                    ├─ Archives (3)
├─ Gestion Utilisateurs (6)                 ├─ Contenu Audio (4)
├─ Gestion Catégories (4)                   ├─ Téléchargement (2)
├─ Gestion Audios (9)                       ├─ Playlists (4)
├─ Authentification (2)                     ├─ Favoris (3)
└─ Navigation (1)                           ├─ Profil (2)
                                            └─ Authentification (2)
```

---

## 🎯 Objectifs Atteints

### ✅ Documentation Complète:
- [x] Diagramme système global créé
- [x] Diagramme admin détaillé créé
- [x] Diagramme journaliste détaillé créé
- [x] Tables descriptives pour chaque cas
- [x] Flux et permissions documentés

### ✅ Clarté Maximale:
- [x] Acteurs identifiés
- [x] Cas d'utilisation numérotés
- [x] Préconditions et postconditions définis
- [x] Étapes détaillées
- [x] Exceptions gérées

### ✅ Utilité:
- [x] Guides pour les développeurs
- [x] Références pour les testeurs
- [x] Documentation pour les users
- [x] Base pour les évolutions futures

---

## 📋 Guide d'Utilisation des Diagrammes

### Pour Développer:
1. Consulter **DIAGRAMME_SYSTEM_GLOBAL.md** pour l'architecture générale
2. Consulter le diagramme du rôle (Admin ou Journaliste)
3. Implémenter les contrôles d'accès (@login_required + is_superuser)
4. Valider chaque cas avec les étapes documentées

### Pour Tester:
1. Créer compte Admin et Journaliste
2. Suivre les cas d'utilisation dans l'ordre
3. Valider permissions et redirections
4. Tester les exceptions et cas limites

### Pour Documenter:
1. Ajouter cas futurs dans le diagramme approprié
2. Mettre à jour tables de permissions
3. Documenter nouvelles routes et vérifications
4. Mettre à jour ce récapitulatif

---

## 🔄 Évolutions Futures

### Cas d'Utilisation à Ajouter:
- [ ] Recherche avancée (Journaliste)
- [ ] Playlists publiques/partageables (Journaliste)
- [ ] Export de playlists (Journaliste)
- [ ] Analytics pour Admin
- [ ] Logs d'audit pour Admin
- [ ] Notifications (futur)
- [ ] API pour intégrations externes

---

## 📞 Ressources

### Fichiers Associés:
- **models.py** - Structure de base de données
- **views.py** - Implémentation des cas
- **urls.py** - Routes et permissions
- **forms.py** - Validation des données

### Diagrammes Complétés:
1. [Système Global](DIAGRAMME_SYSTEM_GLOBAL.md)
2. [Administrateur](DIAGRAMME_ADMIN.md)
3. [Journaliste](DIAGRAMME_JOURNALISTE.md)

---

## 📝 Notes Importantes

### Sécurité:
- Tous les cas admin sont protégés par `@login_required` et `if not request.user.is_superuser`
- Les cas journaliste sont protégés par `@login_required` seulement
- Les suppressions nécessitent confirmation
- Les mots de passe sont hashés

### Performance:
- Compression ZIP niveau 9 (max)
- Décompression à la volée (pas de cache)
- Requêtes optimisées avec select_related/prefetch_related (recommandé)

### Scalabilité:
- Structure prête pour millions d'audios
- Catégories et utilisateurs sans limite théorique
- Playlists et favoris per-user (pas de partage prévu actuellement)

---

**Dernière mise à jour:** Janvier 2026
**Version:** 1.0 - Documentation Complète
**Auteur:** Architecture System
**Status:** ✅ Finalisé
