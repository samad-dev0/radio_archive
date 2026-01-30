# Diagramme de Cas d'Utilisation - Administrateur

## Vue des Cas d'Utilisation de l'Admin

```mermaid
graph TB
    Admin["👨‍💼 Administrateur"]
    
    Dashboard["Accès Tableau de Bord"]
    ViewStats["Voir Statistiques"]
    ViewActivities["Voir Activités Récentes"]
    
    UserMgmt["👥 Gestion Utilisateurs"]
    ListUsers["Lister Tous Utilisateurs"]
    AddUser["Ajouter Nouvel Utilisateur"]
    EditUser["Modifier Utilisateur"]
    DeleteUser["Supprimer Utilisateur"]
    SetRole["Attribuer Rôle"]
    ResetPassword["Réinitialiser Mot de Passe"]
    
    CategoryMgmt["📂 Gestion Catégories"]
    ListCategories["Lister Catégories"]
    AddCategory["Ajouter Catégorie"]
    EditCategory["Modifier Catégorie"]
    DeleteCategory["Supprimer Catégorie"]
    
    AudioMgmt["🎵 Gestion Audio"]
    ListAudios["Lister Tous Audios"]
    AddAudio["Ajouter Audio"]
    EditAudio["Modifier Audio"]
    DeleteAudio["Supprimer Audio"]
    UploadFile["Uploader Fichier Audio"]
    CompressFile["Compresser Fichier"]
    ViewMetadata["Voir Métadonnées"]
    EditMetadata["Modifier Métadonnées"]
    
    Navigation["Navigation"]
    Logout["Se Déconnecter"]
    
    Admin -->|Accède| Dashboard
    Admin -->|Accède| UserMgmt
    Admin -->|Accède| CategoryMgmt
    Admin -->|Accède| AudioMgmt
    Admin -->|Utilise| Navigation
    Admin -->|Effectue| Logout
    
    Dashboard -->|Affiche| ViewStats
    Dashboard -->|Affiche| ViewActivities
    
    UserMgmt -->|Inclus| ListUsers
    UserMgmt -->|Inclus| AddUser
    UserMgmt -->|Inclus| EditUser
    UserMgmt -->|Inclus| DeleteUser
    
    AddUser -->|Effectue| SetRole
    EditUser -->|Effectue| SetRole
    EditUser -->|Peut| ResetPassword
    
    CategoryMgmt -->|Inclus| ListCategories
    CategoryMgmt -->|Inclus| AddCategory
    CategoryMgmt -->|Inclus| EditCategory
    CategoryMgmt -->|Inclus| DeleteCategory
    
    AudioMgmt -->|Inclus| ListAudios
    AudioMgmt -->|Inclus| AddAudio
    AudioMgmt -->|Inclus| EditAudio
    AudioMgmt -->|Inclus| DeleteAudio
    
    AddAudio -->|Effectue| UploadFile
    AddAudio -->|Effectue| CompressFile
    AddAudio -->|Effectue| ViewMetadata
    
    EditAudio -->|Effectue| EditMetadata
    EditAudio -->|Peut| UploadFile
    EditAudio -->|Peut| CompressFile
```

## Détail des Cas d'Utilisation - Administrateur

### 📊 TABLEAU DE BORD

| Cas d'Utilisation | Accéder au Tableau de Bord |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin accède au dashboard avec vue d'ensemble du système |
| **Préconditions** | Admin authentifié et is_superuser=true |
| **Étapes** | 1. Se connecter<br>2. Accéder au dashboard<br>3. Voir les statistiques |
| **Données affichées** | - Nombre total d'audios<br>- Nombre de catégories<br>- Activités récentes (5 derniers)<br>- Comptes utilisateurs actifs |
| **Postconditions** | Vue complète du système affichée |

| Cas d'Utilisation | Voir Statistiques |
|---|---|
| **Acteur** | Administrateur |
| **Description** | Consulter les statistiques détaillées du système |
| **Données** | - Total audios<br>- Total catégories<br>- Utilisateurs<br>- Derniers uploads<br>- Taux de utilisation |

| Cas d'Utilisation | Voir Activités Récentes |
|---|---|
| **Acteur** | Administrateur |
| **Description** | Consulter les 5 derniers fichiers uploadés avec détails |
| **Affichage** | Titre, Catégorie, Producteur, Date upload |

---

### 👥 GESTION DES UTILISATEURS

| Cas d'Utilisation | Lister Tous Utilisateurs |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin consulte la liste de tous les utilisateurs |
| **Préconditions** | Admin authentifié |
| **Étapes** | 1. Accéder à "Gestion Utilisateurs"<br>2. Voir tableau de tous les users |
| **Données affichées** | - ID<br>- Username<br>- Email<br>- Rôle (Admin/Journaliste)<br>- Date de création<br>- Actions (Modifier/Supprimer) |
| **Postconditions** | Liste affichée |

| Cas d'Utilisation | Ajouter Nouvel Utilisateur |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin crée un nouveau compte utilisateur |
| **Préconditions** | Admin authentifié |
| **Étapes** | 1. Cliquer "Ajouter Utilisateur"<br>2. Remplir formulaire<br>3. Attribuer rôle<br>4. Valider |
| **Champs du formulaire** | - Username (requis, unique)<br>- Email (requis, unique)<br>- Prénom<br>- Nom<br>- Rôle (Admin/Journaliste)<br>- Mot de passe temporaire |
| **Validation** | - Username: 3-50 caractères, alphanumériques<br>- Email: format valide<br>- Pas de doublon |
| **Postconditions** | Utilisateur créé<br>Email de confirmation envoyé |
| **Exceptions** | Données invalides → Message d'erreur<br>Utilisateur existe → Erreur doublon |

| Cas d'Utilisation | Modifier Utilisateur |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin modifie les informations d'un utilisateur |
| **Préconditions** | Admin authentifié, utilisateur existe |
| **Étapes** | 1. Sélectionner utilisateur<br>2. Cliquer "Modifier"<br>3. Changer les champs<br>4. Valider |
| **Champs modifiables** | - Email<br>- Prénom<br>- Nom<br>- Rôle<br>- Statut (actif/inactif) |
| **Postconditions** | Utilisateur mis à jour |

| Cas d'Utilisation | Supprimer Utilisateur |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin supprime un compte utilisateur |
| **Préconditions** | Admin authentifié, utilisateur existe |
| **Confirmation** | Message de confirmation obligatoire |
| **Postconditions** | Utilisateur supprimé<br>Ses audios associés conservés avec uploaded_by=NULL |
| **Sécurité** | Impossible de supprimer le propre compte admin |

| Cas d'Utilisation | Attribuer Rôle |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin assigne un rôle à un utilisateur |
| **Rôles disponibles** | - Admin (is_superuser=true)<br>- Journaliste (is_superuser=false) |
| **Étapes** | 1. Sélectionner utilisateur<br>2. Changer rôle<br>3. Valider |
| **Postconditions** | Rôle attribué, permissions mises à jour |

| Cas d'Utilisation | Réinitialiser Mot de Passe |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin réinitialise le mot de passe d'un utilisateur |
| **Étapes** | 1. Sélectionner utilisateur<br>2. Cliquer "Réinitialiser MDP"<br>3. Générer mot de passe temporaire<br>4. Envoyer par email |
| **Postconditions** | Mot de passe temporaire créé et envoyé |

---

### 📂 GESTION DES CATÉGORIES

| Cas d'Utilisation | Lister Catégories |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin consulte toutes les catégories |
| **Étapes** | 1. Menu "Gestion Catégories"<br>2. Voir tableau complet |
| **Données affichées** | - Nom<br>- Description<br>- Nombre d'audios<br>- Date création<br>- Actions (Modifier/Supprimer) |

| Cas d'Utilisation | Ajouter Catégorie |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin crée une nouvelle catégorie d'archives |
| **Étapes** | 1. Cliquer "Ajouter Catégorie"<br>2. Remplir formulaire<br>3. Valider |
| **Champs** | - Nom (requis, unique)<br>- Description (optionnel) |
| **Validation** | Nom: max 100 caractères, unique |
| **Postconditions** | Catégorie créée |

| Cas d'Utilisation | Modifier Catégorie |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin modifie une catégorie |
| **Étapes** | 1. Sélectionner catégorie<br>2. Cliquer "Modifier"<br>3. Changer données<br>4. Valider |
| **Postconditions** | Catégorie mise à jour |

| Cas d'Utilisation | Supprimer Catégorie |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin supprime une catégorie |
| **Confirmation** | Message de confirmation<br>Avertissement si audios associés |
| **Postconditions** | Catégorie et audios associés supprimés |

---

### 🎵 GESTION DES AUDIOS

| Cas d'Utilisation | Lister Tous Audios |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin consulte tous les fichiers audio |
| **Étapes** | 1. Menu "Gestion Audio"<br>2. Voir tableau complet |
| **Données affichées** | - Titre<br>- Catégorie<br>- Producteur<br>- Date enregistrement<br>- Durée<br>- Taille fichier<br>- Uploadé par<br>- Actions |

| Cas d'Utilisation | Ajouter Audio |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin ajoute un nouveau fichier audio à l'archive |
| **Préconditions** | Catégories existent |
| **Étapes** | 1. Cliquer "Ajouter Audio"<br>2. Remplir formulaire<br>3. Sélectionner fichier (drag & drop)<br>4. Valider |
| **Champs du formulaire** | **Obligatoires:**<br>- Titre<br>- Catégorie<br>- Numéro de bande<br>- Numéro d'enregistrement<br>- Producteur/Réalisateur<br>- Date enregistrement<br>- Date diffusion<br>- Vitesse<br>- Fichier audio<br><br>**Optionnels:**<br>- Sous-titre<br>- Durée (auto-détectée)<br>- Description |
| **Formats acceptés** | MP3, WAV, AAC, OGG |
| **Taille max** | 100 MB |
| **Traitement du fichier** | 1. Compression ZIP automatique<br>2. Calcul des métadonnées<br>3. Vérification intégrité |
| **Validation** | Tous les champs obligatoires<br>Fichier valide et non corrompu<br>Pas de doublon titre+catégorie |
| **Postconditions** | Fichier compressé et archivé<br>Métadonnées sauvegardées<br>uploaded_by = Admin actuel |
| **Exceptions** | Fichier invalide → Erreur<br>Fichier trop gros → Erreur<br>Format non supporté → Erreur |

| Cas d'Utilisation | Modifier Audio |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin modifie les informations ou le fichier d'un audio |
| **Préconditions** | Audio existe |
| **Étapes** | 1. Sélectionner audio<br>2. Cliquer "Modifier"<br>3. Changer les champs<br>4. Optionnel: nouveau fichier<br>5. Valider |
| **Champs modifiables** | Tous sauf uploaded_by et uploaded_at |
| **Mise à jour fichier** | Si nouveau fichier: compression et remplacement<br>Ancien fichier supprimé |
| **Postconditions** | Audio mis à jour<br>updated_at actualisé |

| Cas d'Utilisation | Supprimer Audio |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin supprime un fichier audio de l'archive |
| **Préconditions** | Audio existe |
| **Confirmation** | Message de confirmation obligatoire |
| **Suppression** | Fichier physique + BD + références |
| **Postconditions** | Audio supprimé définitivement |
| **Sécurité** | Log de suppression conservé |

| Cas d'Utilisation | Uploader Fichier Audio |
|---|---|
| **Acteur** | Administrateur (via Ajouter/Modifier) |
| **Description** | Télécharger un fichier audio |
| **Méthodes** | - Clic sur zone upload<br>- Drag & drop<br>- Sélection fichier |
| **Validation** | Format + Taille |

| Cas d'Utilisation | Compresser Fichier |
|---|---|
| **Acteur** | Système (automatique) |
| **Description** | Compression automatique du fichier en ZIP |
| **Compression** | ZIP_DEFLATED, niveau 9 (max) |
| **Nom original** | Conservé dans l'archive |
| **Postconditions** | Fichier original compressé et sauvegardé |

| Cas d'Utilisation | Voir Métadonnées |
|---|---|
| **Acteur** | Administrateur |
| **Description** | Consulter toutes les métadonnées d'un audio |
| **Données** | - Titre, Sous-titre<br>- Catégorie<br>- Numéro bande/enregistrement<br>- Producteur<br>- Dates (enregistrement, diffusion, upload)<br>- Durée, Vitesse<br>- Uploadé par<br>- Taille fichier<br>- Nombre de lectures |

| Cas d'Utilisation | Modifier Métadonnées |
|---|---|
| **Acteur** | Administrateur |
| **Description** | Corriger ou compléter les métadonnées |
| **Champs** | Tous les champs de métadonnées |
| **Postconditions** | Métadonnées mises à jour |

---

### 🚪 NAVIGATION ET SÉCURITÉ

| Cas d'Utilisation | Se Déconnecter |
|---|---|
| **Acteur** | Administrateur |
| **Description** | L'admin ferme sa session |
| **Étapes** | 1. Cliquer "Déconnexion"<br>2. Confirmation<br>3. Redirection login |
| **Postconditions** | Session fermée, cookies cleared |

---

## Permissions Détaillées - Administrateur

### ✅ Actions Autorisées

| Module | Permission |
|--------|-----------|
| **Dashboard** | Accès complet, statistiques |
| **Utilisateurs** | CRUD complet (Create, Read, Update, Delete) |
| **Catégories** | CRUD complet |
| **Audios** | CRUD complet + compression + édition fichier |
| **Téléchargement** | Décompression automatique des fichiers |
| **Gestion de rôles** | Attribution Admin/Journaliste |

### ❌ Actions Interdites

- Supprimer son propre compte admin
- Modifier les fichiers d'autres admins (sauf sa propre session)

---

## Flux de Sécurité - Administrateur

```
1. Authentification obligatoire
   └─> is_superuser = true

2. Accès dashboard
   └─> Redirection si non-admin

3. Chaque action admin
   └─> Vérification is_superuser
   └─> Log d'action (non implémenté, recommandé)

4. Suppression
   └─> Confirmation utilisateur
   └─> Sauvegarde pour audit (recommandé)

5. Déconnexion
   └─> Session fermée
   └─> Redirection vers login
```

---

**Dernière mise à jour:** Janvier 2026
**Version:** 1.0 - Administrateur
**Rôle:** is_superuser = true
