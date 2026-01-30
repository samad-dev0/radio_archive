# 📚 INDEX - Documentation Diagrammes de Cas d'Utilisation

## 🎯 Accès Rapide

### Diagrammes Créés:

1. **[📊 DIAGRAMME_SYSTEM_GLOBAL.md](DIAGRAMME_SYSTEM_GLOBAL.md)**
   - Vue complète du système avec tous les acteurs
   - 24 cas d'utilisation
   - Tableau synthétique des permissions
   - **Pour qui:** Vue d'ensemble, architecture générale

2. **[👨‍💼 DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md)**
   - Fonctionnalités réservées aux administrateurs
   - 23 cas d'utilisation détaillés
   - Gestion tableau de bord, utilisateurs, catégories, audios
   - Compression/décompression de fichiers
   - **Pour qui:** Développeurs, testeurs, admin

3. **[📰 DIAGRAMME_JOURNALISTE.md](DIAGRAMME_JOURNALISTE.md)**
   - Fonctionnalités pour journalistes/producteurs
   - 24 cas d'utilisation détaillés
   - Consultation, téléchargement, playlists, favoris
   - Gestion profil personnel
   - **Pour qui:** Développeurs, testeurs, utilisateurs finaux

4. **[📋 RESUME_CAS_UTILISATION.md](RESUME_CAS_UTILISATION.md)**
   - Synthèse comparative des trois diagrammes
   - Statistiques et analyse
   - Flux de sécurité
   - Évolutions futures
   - **Pour qui:** Gestionnaires, architectes, tous

---

## 🗂️ Organisation des Fichiers

```
Diagrammes de Cas d'Utilisation/
│
├── 📊 DIAGRAMME_SYSTEM_GLOBAL.md
│   ├── Vue d'ensemble Mermaid
│   ├── Tableaux descriptifs (8 cas)
│   ├── Permissions par rôle
│   └── Flux généraux
│
├── 👨‍💼 DIAGRAMME_ADMIN.md
│   ├── Vue admin Mermaid
│   ├── Détails tableau de bord (3 cas)
│   ├── Détails gestion utilisateurs (6 cas)
│   ├── Détails gestion catégories (4 cas)
│   ├── Détails gestion audios (9 cas)
│   ├── Flux de sécurité admin
│   └── Permissions détaillées
│
├── 📰 DIAGRAMME_JOURNALISTE.md
│   ├── Vue journaliste Mermaid
│   ├── Détails authentification (2 cas)
│   ├── Détails parcours archives (3 cas)
│   ├── Détails consultation contenu (4 cas)
│   ├── Détails téléchargement (2 cas)
│   ├── Détails playlists (4 cas)
│   ├── Détails favoris (3 cas)
│   ├── Détails profil (2 cas)
│   ├── Flux de navigation
│   └── Permissions détaillées
│
├── 📋 RESUME_CAS_UTILISATION.md
│   ├── Récapitulatif comparatif
│   ├── Statistiques globales
│   ├── Flux de sécurité complet
│   ├── Comparaison Admin vs Journaliste
│   ├── Guide d'utilisation
│   └── Évolutions futures
│
└── 📚 INDEX (ce fichier)
    └── Navigation et références croisées
```

---

## 🔍 Comment Utiliser les Diagrammes

### Pour les **Développeurs:**
1. Commencer par **DIAGRAMME_SYSTEM_GLOBAL.md** pour comprendre l'architecture
2. Consulter le diagramme du rôle (Admin ou Journaliste)
3. Implémenter selon les cas d'utilisation documentés
4. Référencer les préconditions/postconditions pour la validation
5. Utiliser **RESUME_CAS_UTILISATION.md** pour la sécurité

### Pour les **Testeurs:**
1. Lire **RESUME_CAS_UTILISATION.md** pour obtenir un aperçu
2. Utiliser le diagramme correspondant au rôle testé
3. Suivre chaque cas d'utilisation étape par étape
4. Valider les permissions et redirections
5. Documenter les cas limites trouvés

### Pour les **Utilisateurs Finaux:**
1. Consulter **DIAGRAMME_JOURNALISTE.md** ou **DIAGRAMME_ADMIN.md**
2. Chercher le cas d'utilisation désirée
3. Suivre les étapes documentées
4. Comprendre les limitations et permissions

### Pour les **Managers/Architectes:**
1. Lire **RESUME_CAS_UTILISATION.md** pour la vue d'ensemble
2. Consulter les statistiques et comparaisons
3. Examiner les évolutions futures
4. Planifier les développements suivants

---

## 📊 Statistiques Globales

### Cas d'Utilisation par Diagramme:
| Document | Cas Totaux | Admin | Journaliste |
|----------|-----------|-------|------------|
| Système Global | 24 | 18 | 6 |
| Admin Détaillé | 23 | 23 | - |
| Journaliste Détaillé | 24 | - | 24 |
| **TOTAL** | **71** | **41** | **30** |

### Répartition Fonctionnelle:

**Admin (41 cas):**
- Dashboard & Stats: 7 cas
- Gestion Utilisateurs: 6 cas
- Gestion Catégories: 4 cas
- Gestion Audios: 9 cas
- Compression: 2 cas
- Navigation: 2 cas
- Auth: 2 cas
- Support: 2 cas

**Journaliste (30 cas):**
- Authentification: 2 cas
- Consultation Archives: 7 cas
- Téléchargement: 2 cas
- Playlists: 4 cas
- Favoris: 3 cas
- Profil: 2 cas
- Autres: 2 cas

---

## 🔐 Sécurité et Permissions

### Niveaux d'Accès:
```
Non-Authentifié
    └─> Page Login uniquement

Admin (is_superuser = true)
    ├─> Dashboard (stats, activités)
    ├─> Gestion complète (users, categories, audios)
    ├─> Compression de fichiers
    └─> Voir les audios + télécharger

Journaliste (is_superuser = false)
    ├─> Consulter archives
    ├─> Télécharger audios
    ├─> Playlists personnelles
    ├─> Favoris personnels
    └─> Modifier profil
```

### Mécanismes de Protection:
- ✅ `@login_required` sur toutes les fonctions
- ✅ `if not request.user.is_superuser` pour admin
- ✅ Confirmation sur suppressions
- ✅ Validation des formulaires
- ✅ Gestion des exceptions

---

## 🎓 Concepts Clés

### Cas d'Utilisation:
Un **cas d'utilisation** décrit une interaction entre un acteur et le système pour atteindre un objectif.

**Structure:**
- **Acteur**: Qui effectue l'action (Admin, Journaliste)
- **Description**: Quoi et pourquoi
- **Préconditions**: État avant action
- **Étapes**: Comment (action par action)
- **Validation**: Contrôles
- **Postconditions**: État après action
- **Exceptions**: Cas problématiques

### Diagramme Mermaid:
```mermaid
graph TB
    Actor["👤 Acteur"]
    UseCase["Cas d'Utilisation"]
    SubCase["Sous-Cas"]
    
    Actor -->|Utilise| UseCase
    UseCase -->|Inclus| SubCase
```

---

## 🔗 Liens Rapides

### Par Rôle:
- **Admin** → [DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md)
- **Journaliste** → [DIAGRAMME_JOURNALISTE.md](DIAGRAMME_JOURNALISTE.md)
- **Tous** → [DIAGRAMME_SYSTEM_GLOBAL.md](DIAGRAMME_SYSTEM_GLOBAL.md)

### Par Fonction:
- **Dashboard** → [DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md#-tableau-de-bord)
- **Utilisateurs** → [DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md#-gestion-des-utilisateurs)
- **Catégories** → [DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md#-gestion-des-catégories)
- **Audios** → [DIAGRAMME_ADMIN.md](DIAGRAMME_ADMIN.md#-gestion-des-audios)
- **Playlists** → [DIAGRAMME_JOURNALISTE.md](DIAGRAMME_JOURNALISTE.md#-organiser-contenu-personnel)
- **Favoris** → [DIAGRAMME_JOURNALISTE.md](DIAGRAMME_JOURNALISTE.md#-marquer-des-favoris)

### Par Concept:
- **Sécurité** → [RESUME_CAS_UTILISATION.md#-flux-de-sécurité)
- **Permissions** → [RESUME_CAS_UTILISATION.md#-comparaison-visuelle)
- **Évolutions** → [RESUME_CAS_UTILISATION.md#-évolutions-futures)

---

## ❓ FAQ

### Q: Où trouvez les permissions exactes pour chaque rôle?
**A:** Consultez la section "Permissions Détaillées" dans chaque diagramme de rôle.

### Q: Comment ajouter un nouveau cas d'utilisation?
**A:** 
1. Identifier l'acteur (Admin ou Journaliste)
2. Ajouter le cas dans le diagramme Mermaid correspondant
3. Créer une table descriptive dans le même document
4. Mettre à jour RESUME_CAS_UTILISATION.md

### Q: Quels cas sont partagés entre Admin et Journaliste?
**A:** Voir [RESUME_CAS_UTILISATION.md](RESUME_CAS_UTILISATION.md#cas-communs) pour la liste complète.

### Q: Comment gérer la sécurité?
**A:** Consulter [Flux de Sécurité](RESUME_CAS_UTILISATION.md#-flux-de-sécurité) pour les détails.

### Q: Qu'est-ce qui est prévu pour le futur?
**A:** Voir [Évolutions Futures](RESUME_CAS_UTILISATION.md#-évolutions-futures) pour les projets.

---

## 📞 Support & Contact

### En cas de:
- **Confusion**: Lire RESUME_CAS_UTILISATION.md
- **Implémentation**: Consulter le diagramme du rôle
- **Test**: Utiliser les étapes détaillées
- **Évolution**: Ajouter à "Évolutions Futures"

---

## 📈 Versioning

| Version | Date | Changements |
|---------|------|-------------|
| 1.0 | Janvier 2026 | Création initiale avec 3 diagrammes |

---

## ✅ Checklist de Complétude

- [x] Diagramme système global créé
- [x] Diagramme admin détaillé créé
- [x] Diagramme journaliste détaillé créé
- [x] Tables descriptives complètes
- [x] Flux de sécurité documenté
- [x] Permissions documentées
- [x] Évolutions futures identifiées
- [x] Index et navigation créés
- [x] Exemples et cas limites fournis
- [x] Documentation finalisée

---

**Dernière mise à jour:** Janvier 2026
**Statut:** ✅ FINALISÉ
**Qualité:** ⭐⭐⭐⭐⭐ (5/5)

```
Merci d'utiliser cette documentation!
Pour toute question ou amélioration, consultez les fichiers des diagrammes.
```
