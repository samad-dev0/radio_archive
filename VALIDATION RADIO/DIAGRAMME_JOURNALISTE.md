# Diagramme de Cas d'Utilisation - Journaliste/Producteur

## Vue des Cas d'Utilisation du Journaliste

```mermaid
graph TB
    Journaliste["📰 Journaliste/Producteur"]
    
    Auth["🔐 Authentification"]
    Login["Se Connecter"]
    Logout["Se Déconnecter"]
    
    Browse["📚 Parcourir Archives"]
    ViewCategories["Consulter Catégories"]
    ViewCategoryDetail["Voir Détails Catégorie"]
    SearchAudio["Rechercher Audio"]
    
    Consume["🎵 Consulter Contenu Audio"]
    ViewAudioList["Voir Liste Audios"]
    ViewAudioDetail["Consulter Détails Audio"]
    PlayAudio["Écouter Audio"]
    ViewMetadata["Voir Métadonnées Complètes"]
    
    Download["⬇️ Télécharger Contenu"]
    DownloadAudio["Télécharger Fichier Audio"]
    DecompressFile["Décompression Automatique"]
    
    Organize["📝 Organiser Contenu Personnel"]
    CreatePlaylist["Créer Playlist"]
    AddToPlaylist["Ajouter Audio à Playlist"]
    RemoveFromPlaylist["Retirer de Playlist"]
    ManagePlaylist["Gérer Playlists"]
    
    Favorite["❤️ Marquer Favoris"]
    AddFavorite["Ajouter aux Favoris"]
    RemoveFavorite["Retirer des Favoris"]
    ViewFavorites["Voir Mes Favoris"]
    
    Profile["👤 Gestion Profil"]
    ViewProfile["Voir Profil"]
    EditPreferences["Modifier Préférences"]
    
    Journaliste -->|Utilise| Auth
    Journaliste -->|Accède| Browse
    Journaliste -->|Accède| Consume
    Journaliste -->|Accède| Download
    Journaliste -->|Accède| Organize
    Journaliste -->|Accède| Favorite
    Journaliste -->|Accède| Profile
    
    Auth -->|Inclus| Login
    Auth -->|Inclus| Logout
    
    Browse -->|Inclus| ViewCategories
    Browse -->|Inclus| ViewCategoryDetail
    Browse -->|Inclus| SearchAudio
    
    Consume -->|Inclus| ViewAudioList
    Consume -->|Inclus| ViewAudioDetail
    Consume -->|Inclus| PlayAudio
    Consume -->|Inclus| ViewMetadata
    
    Download -->|Inclus| DownloadAudio
    DownloadAudio -->|Effectue| DecompressFile
    
    Organize -->|Inclus| CreatePlaylist
    Organize -->|Inclus| AddToPlaylist
    Organize -->|Inclus| RemoveFromPlaylist
    Organize -->|Inclus| ManagePlaylist
    
    Favorite -->|Inclus| AddFavorite
    Favorite -->|Inclus| RemoveFavorite
    Favorite -->|Inclus| ViewFavorites
    
    Profile -->|Inclus| ViewProfile
    Profile -->|Inclus| EditPreferences
```

## Détail des Cas d'Utilisation - Journaliste

### 🔐 AUTHENTIFICATION

| Cas d'Utilisation | Se Connecter |
|---|---|
| **Acteur** | Journaliste Non Authentifié |
| **Description** | Le journaliste se connecte au système pour accéder à l'archive |
| **Étapes** | 1. Accéder à la page de login<br>2. Entrer username<br>3. Entrer password<br>4. Cliquer "Se connecter"<br>5. Validation des identifiants |
| **Préconditions** | Compte existant créé par admin<br>Compte actif (non supprimé) |
| **Validation** | Username + Password corrects<br>Compte non désactivé |
| **Postconditions** | Session ouverte<br>Redirection vers page d'accueil |
| **Exceptions** | Identifiants incorrects → Message d'erreur<br>Compte désactivé → Accès refusé |
| **Sécurité** | Password en hash<br>Protection contre brute force (optionnel) |

| Cas d'Utilisation | Se Déconnecter |
|---|---|
| **Acteur** | Journaliste Authentifié |
| **Description** | Le journaliste ferme sa session |
| **Étapes** | 1. Cliquer "Déconnexion" (coin haut droit)<br>2. Session fermée<br>3. Redirection vers login |
| **Postconditions** | Session cleared<br>Accès refusé sans nouvelle auth |

---

### 📚 PARCOURIR LES ARCHIVES

| Cas d'Utilisation | Consulter Catégories |
|---|---|
| **Acteur** | Journaliste Authentifié |
| **Description** | Le journaliste voit la liste de toutes les catégories d'archives |
| **Préconditions** | Utilisateur authentifié et connecté |
| **Étapes** | 1. Cliquer "Catégories" dans le menu<br>2. Afficher tableau des catégories<br>3. Consulter les détails |
| **Données affichées** | - Nom de la catégorie<br>- Description<br>- Nombre d'audios<br>- Lien vers détails |
| **Postconditions** | Liste visible et navigable |
| **Remarques** | Vue en lecture seule (pas de modification) |

| Cas d'Utilisation | Voir Détails Catégorie |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste consulte tous les audios d'une catégorie |
| **Préconditions** | Catégorie existe |
| **Étapes** | 1. Cliquer sur une catégorie<br>2. Afficher liste audios de la catégorie<br>3. Voir métadonnées sommaires |
| **Données affichées** | - Audios de la catégorie<br>- Titre<br>- Producteur<br>- Date enregistrement<br>- Durée |
| **Postconditions** | Liste d'audios affichée |

| Cas d'Utilisation | Rechercher Audio |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste cherche un audio spécifique (non implémenté actuellement) |
| **Préconditions** | Fonction de recherche disponible |
| **Étapes** | 1. Entrer terme de recherche<br>2. Sélectionner critères (catégorie, producteur, date)<br>3. Afficher résultats |
| **Critères de recherche** | - Titre<br>- Producteur<br>- Catégorie<br>- Date enregistrement<br>- Durée |
| **Postconditions** | Résultats filtrés affichés |
| **Note** | À développer dans version future |

---

### 🎵 CONSULTER LE CONTENU AUDIO

| Cas d'Utilisation | Voir Liste Audios |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste consulte la liste des audios d'une catégorie |
| **Préconditions** | Authentifié, catégorie sélectionnée |
| **Données affichées** | - Titre<br>- Sous-titre<br>- Producteur<br>- Date enregistrement<br>- Durée<br>- Actions (Détails, Télécharger) |
| **Tri possible** | - Par titre<br>- Par date<br>- Par producteur (futur) |
| **Postconditions** | Liste affichée et clickable |

| Cas d'Utilisation | Consulter Détails Audio |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste accède à la page détail complète d'un audio |
| **Préconditions** | Audio existe, journaliste authentifié |
| **Étapes** | 1. Sélectionner un audio<br>2. Cliquer "Voir Détails"<br>3. Afficher page complète |
| **Données complètes** | - Titre + Sous-titre<br>- Catégorie<br>- Producteur<br>- Numéro bande<br>- Numéro enregistrement<br>- Date enregistrement<br>- Date diffusion<br>- Durée (HH:MM:SS)<br>- Vitesse<br>- Description (si présente)<br>- Taille fichier<br>- Uploadé par<br>- Uploadé à (date/heure)<br>- Nombre de lectures |
| **Postconditions** | Page détails affichée |
| **Remarques** | Information complète de l'archive |

| Cas d'Utilisation | Écouter Audio |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste lit le fichier audio depuis la page détails |
| **Préconditions** | Audio affiché, fichier accessible |
| **Étapes** | 1. Page détails audio ouverte<br>2. Lecteur audio visible<br>3. Cliquer "Play"<br>4. Audio joué en streaming |
| **Contrôles du lecteur** | - Play / Pause<br>- Volume<br>- Barre de progression<br>- Durée affichée |
| **Postconditions** | Audio en lecture<br>Compteur de lectures incrémenté |
| **Format support** | MP3, WAV, AAC, OGG (décompression auto) |
| **Remarques** | Pas d'enregistrement local automatique |

| Cas d'Utilisation | Voir Métadonnées Complètes |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste consulte toutes les métadonnées archivées |
| **Préconditions** | Page détails audio ouverte |
| **Données visibles** | Tous les champs du formulaire d'archive<br>+ Informations système (uploads, lectures) |
| **Postconditions** | Métadonnées affichées |

---

### ⬇️ TÉLÉCHARGER DU CONTENU

| Cas d'Utilisation | Télécharger Fichier Audio |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste télécharge un fichier audio vers son ordinateur |
| **Préconditions** | Audio existe<br>Journaliste authentifié |
| **Étapes** | 1. Page détails audio<br>2. Cliquer bouton "Télécharger"<br>3. Fichier compressé récupéré<br>4. Décompression automatique<br>5. Fichier téléchargé localement |
| **Format fichier** | Fichier original restauré (pas de .zip)<br>Nom = nom original d'upload |
| **Processus** | Fichier stocké compressé (ZIP) sur serveur<br>Décompression à la volée au téléchargement<br>Utilisateur reçoit fichier original |
| **Formats supportés** | MP3, WAV, AAC, OGG, etc. |
| **Taille max reçue** | Jusqu'à 100 MB (décompressé) |
| **Vitesse download** | Dépend du réseau<br>Pas de limite côté serveur |
| **Postconditions** | Fichier sur l'ordinateur du journaliste |
| **Sécurité** | Journaliste peut télécharger n'importe quel audio |
| **Remarques** | La compression réduit la taille du stockage |

| Cas d'Utilisation | Décompression Automatique |
|---|---|
| **Acteur** | Système |
| **Description** | Décompression du fichier lors du téléchargement |
| **Processus** | 1. Récupérer fichier .zip du serveur<br>2. Extraire le fichier original<br>3. Envoyer au navigateur<br>4. Supprimer fichier temporaire |
| **Transparence** | Utilisateur ne voit que le fichier original |
| **Performance** | Décompression rapide (local) |
| **Postconditions** | Fichier original reçu |

---

### 📝 ORGANISER CONTENU PERSONNEL

| Cas d'Utilisation | Créer Playlist |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste crée une playlist personnelle d'audios |
| **Préconditions** | Authentifié |
| **Étapes** | 1. Menu "Mes Playlists"<br>2. Cliquer "Créer Playlist"<br>3. Entrer nom et description<br>4. Valider |
| **Champs du formulaire** | - Nom (requis)<br>- Description (optionnel)<br>- Public/Privé (optionnel) |
| **Validation** | Nom requis, max 100 caractères |
| **Postconditions** | Playlist vide créée<br>Prête à recevoir audios |
| **Remarques** | Chaque journaliste a ses propres playlists |

| Cas d'Utilisation | Ajouter Audio à Playlist |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste ajoute un audio à une de ses playlists |
| **Préconditions** | Audio et playlist existent<br>Playlist appartient au journaliste |
| **Étapes** | 1. Page détails audio<br>2. Menu "Ajouter à playlist"<br>3. Sélectionner playlist<br>4. Valider |
| **Alternatives** | Depuis une liste d'audios: checkbox + action en masse |
| **Postconditions** | Audio ajouté à la playlist<br>Ordre défini par ajout |
| **Limitation** | Un même audio pas 2x dans une playlist |

| Cas d'Utilisation | Retirer de Playlist |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste retire un audio d'une playlist |
| **Préconditions** | Audio dans la playlist |
| **Étapes** | 1. Ouvrir playlist<br>2. Cliquer "Retirer" sur l'audio<br>3. Confirmation |
| **Postconditions** | Audio retiré (audio reste en archive) |

| Cas d'Utilisation | Gérer Playlists |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste gère ses playlists (renommer, supprimer, réorganiser) |
| **Actions disponibles** | - Renommer playlist<br>- Changer description<br>- Réorganiser ordre audios<br>- Supprimer playlist<br>- Changer visibilité (public/privé) |
| **Postconditions** | Playlists mises à jour |
| **Sécurité** | Journaliste peut modifier que ses playlists |

---

### ❤️ MARQUER DES FAVORIS

| Cas d'Utilisation | Ajouter aux Favoris |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste marque un audio comme favori |
| **Préconditions** | Audio existe<br>Journaliste authentifié |
| **Étapes** | 1. Page détails audio<br>2. Cliquer icône cœur / "Ajouter aux favoris"<br>3. Audio ajouté |
| **Postconditions** | Audio marqué comme favori<br>Visible dans "Mes Favoris" |
| **Unicité** | Un audio peut être favori qu'une fois par journaliste |

| Cas d'Utilisation | Retirer des Favoris |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste retire un favori |
| **Étapes** | 1. Cliquer icône cœur (rempli) / "Retirer des favoris"<br>2. Confirmé |
| **Postconditions** | Audio retiré des favoris |

| Cas d'Utilisation | Voir Mes Favoris |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste consulte sa liste de favoris personnels |
| **Étapes** | 1. Menu "Mes Favoris"<br>2. Afficher liste complète |
| **Données affichées** | - Titre<br>- Catégorie<br>- Producteur<br>- Actions (Détails, Retirer) |
| **Tri possible** | - Par titre<br>- Par date ajout<br>- Par catégorie |
| **Postconditions** | Liste affichée |

---

### 👤 GESTION DU PROFIL

| Cas d'Utilisation | Voir Profil |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste voit son profil personnel |
| **Données affichées** | - Nom complet<br>- Email<br>- Date création compte<br>- Nombre de playlists<br>- Nombre de favoris<br>- Catégories préférées |
| **Postconditions** | Profil affichée |

| Cas d'Utilisation | Modifier Préférences |
|---|---|
| **Acteur** | Journaliste |
| **Description** | Le journaliste modifie ses préférences |
| **Champs modifiables** | - Bio (optionnel)<br>- Photo de profil<br>- Catégories préférées (sélection multiple)<br>- Notification (futur) |
| **Étapes** | 1. Accéder à "Profil"<br>2. Cliquer "Modifier Préférences"<br>3. Changer les données<br>4. Valider |
| **Postconditions** | Préférences mises à jour |
| **Sécurité** | Cannot modify password via cette page |

---

## Permissions Détaillées - Journaliste

### ✅ Actions Autorisées

| Fonctionnalité | Permission |
|---|---|
| **Authentification** | Login / Logout |
| **Consultation** | Lire toutes les catégories |
| **Consultation** | Lire tous les audios avec métadonnées |
| **Écoute** | Jouer audio en streaming |
| **Téléchargement** | Télécharger fichiers audio (décompression auto) |
| **Playlists** | Créer, modifier, supprimer SES playlists |
| **Favoris** | Ajouter/retirer de ses favoris |
| **Profil** | Voir et modifier son profil et préférences |

### ❌ Actions Interdites

- ❌ Créer/modifier/supprimer catégories
- ❌ Ajouter/modifier/supprimer audios
- ❌ Gérer utilisateurs
- ❌ Accès au tableau de bord admin
- ❌ Modifier les playlists d'autres journalistes
- ❌ Modifier les favoris d'autres journalistes
- ❌ Changer le mot de passe (via profil)
- ❌ Changer le rôle

---

## Flux de Navigation - Journaliste

```
┌─────────────────┐
│   PAGE LOGIN    │
└────────┬────────┘
         │ (credentials OK)
         ▼
┌─────────────────┐
│  ACCUEIL / MENU │◄─────┐
└────────┬────────┘      │
         │               │
    ┌────┴────┐          │
    │          │          │
    ▼          ▼          │
┌───────────┐ ┌────────────┐
│CATÉGORIES │ │PLAYLISTS   │
└─────┬─────┘ └────────────┘
      │
      ▼
┌──────────────┐
│DÉTAIL AUDIO  │
└─────┬────────┘
      │
  ┌───┴───┐
  │       │
  ▼       ▼
 JOUER  TÉLÉCH.
  │
  └─────→ FAVORIS
          └─────→ Déconnexion
```

---

## Contraste Admin vs Journaliste

| Fonction | Admin | Journaliste |
|----------|-------|------------|
| Authentification | ✅ | ✅ |
| Consulter archives | ✅ | ✅ |
| Télécharger audios | ✅ | ✅ |
| Ajouter audio | ✅ | ❌ |
| Modifier audio | ✅ | ❌ |
| Supprimer audio | ✅ | ❌ |
| Gérer catégories | ✅ | ❌ |
| Gérer utilisateurs | ✅ | ❌ |
| Tableau de bord | ✅ | ❌ |
| Créer playlists | ✅ | ✅ |
| Marquer favoris | ✅ | ✅ |
| Modifier profil | ✅ | ✅ |

---

**Dernière mise à jour:** Janvier 2026
**Version:** 1.0 - Journaliste/Producteur
**Rôle:** is_superuser = false
