# Diagramme de Cas d'Utilisation - Système Complet

## Vue d'ensemble du système d'archivage audio

```mermaid
graph TB
    Actor1["👤 Utilisateur Non Authentifié"]
    Admin["👨‍💼 Administrateur"]
    Journaliste["📰 Journaliste/Producteur"]
    
    Login["Authentification"]
    ViewCategories["Consulter Catégories"]
    ViewAudio["Consulter Audio"]
    Download["Télécharger Audio"]
    
    ManageUsers["Gérer Utilisateurs"]
    AddUser["Ajouter Utilisateur"]
    EditUser["Modifier Utilisateur"]
    DeleteUser["Supprimer Utilisateur"]
    
    ManageCategories["Gérer Catégories"]
    AddCategory["Ajouter Catégorie"]
    EditCategory["Modifier Catégorie"]
    DeleteCategory["Supprimer Catégorie"]
    
    ManageAudio["Gérer Audio"]
    AddAudio["Ajouter Audio"]
    EditAudio["Modifier Audio"]
    DeleteAudio["Supprimer Audio"]
    ViewStats["Voir Statistiques"]
    
    Dashboard["Accès au Tableau de Bord"]
    Logout["Déconnexion"]
    
    Actor1 -->|Utilise| Login
    
    Admin -->|Effectue| ManageUsers
    Admin -->|Effectue| ManageCategories
    Admin -->|Effectue| ManageAudio
    Admin -->|Accède| Dashboard
    Admin -->|Utilise| Logout
    Admin -->|Peut voir| ViewStats
    
    Journaliste -->|Utilise| ViewCategories
    Journaliste -->|Utilise| ViewAudio
    Journaliste -->|Peut| Download
    Journaliste -->|Utilise| Logout
    
    ManageUsers -->|Inclus| AddUser
    ManageUsers -->|Inclus| EditUser
    ManageUsers -->|Inclus| DeleteUser
    
    ManageCategories -->|Inclus| AddCategory
    ManageCategories -->|Inclus| EditCategory
    ManageCategories -->|Inclus| DeleteCategory
    
    ManageAudio -->|Inclus| AddAudio
    ManageAudio -->|Inclus| EditAudio
    ManageAudio -->|Inclus| DeleteAudio
    
    ViewCategories -->|Affiche| Dashboard
    ViewAudio -->|Affiche| ViewStats
```

## Détail des Cas d'Utilisation

### 1️⃣ Authentification
| Cas d'Utilisation | Se Connecter |
|---|---|
| **Acteur Principal** | Utilisateur Non Authentifié |
| **Description** | L'utilisateur entre ses identifiants pour accéder au système |
| **Préconditions** | Utilisateur a un compte valide dans le système |
| **Étapes** | 1. Accéder à la page de login<br>2. Entrer username et password<br>3. Cliquer sur "Se connecter"<br>4. Valider les identifiants |
| **Postconditions** | Utilisateur connecté et redirigé vers la page appropriée |
| **Exceptions** | Identifiants incorrects → Afficher message d'erreur |

### 2️⃣ Navigation et Consultation
| Cas d'Utilisation | Consulter Catégories |
|---|---|
| **Acteur Principal** | Journaliste / Admin |
| **Description** | L'utilisateur consulte la liste des catégories d'archives audio |
| **Préconditions** | Utilisateur authentifié |
| **Étapes** | 1. Cliquer sur "Catégories" dans le menu<br>2. Voir la liste des catégories |
| **Postconditions** | Liste des catégories affichée |

| Cas d'Utilisation | Consulter Audio |
|---|---|
| **Acteur Principal** | Journaliste / Admin |
| **Description** | L'utilisateur consulte les détails d'un fichier audio |
| **Préconditions** | Utilisateur authentifié |
| **Étapes** | 1. Sélectionner une catégorie<br>2. Cliquer sur un fichier audio<br>3. Afficher les détails |
| **Postconditions** | Détails du fichier affichés |

### 3️⃣ Gestion Audio
| Cas d'Utilisation | Ajouter Audio |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin ajoute un nouveau fichier audio avec ses métadonnées |
| **Préconditions** | Admin authentifié et autorisé |
| **Étapes** | 1. Accéder à "Gestion Audio"<br>2. Cliquer sur "Ajouter Audio"<br>3. Remplir le formulaire<br>4. Sélectionner le fichier<br>5. Soumettre |
| **Postconditions** | Fichier audio compressé et archivé |
| **Données sauvegardées** | Titre, Sous-titre, Catégorie, Numéro de bande, Producteur, Dates, Durée, Vitesse |

| Cas d'Utilisation | Modifier Audio |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin modifie les informations d'un fichier audio existant |
| **Préconditions** | Admin authentifié, audio existe |
| **Étapes** | 1. Sélectionner l'audio à modifier<br>2. Cliquer "Modifier"<br>3. Changer les données<br>4. Valider |
| **Postconditions** | Audio mis à jour |

| Cas d'Utilisation | Supprimer Audio |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin supprime un fichier audio de l'archive |
| **Préconditions** | Admin authentifié, audio existe |
| **Postconditions** | Audio supprimé définitivement |

### 4️⃣ Gestion Catégories
| Cas d'Utilisation | Ajouter Catégorie |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin crée une nouvelle catégorie d'archives |
| **Étapes** | 1. Menu "Gestion Catégories"<br>2. Cliquer "Ajouter"<br>3. Entrer nom et description<br>4. Valider |
| **Postconditions** | Catégorie créée |

| Cas d'Utilisation | Modifier Catégorie |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin modifie les informations d'une catégorie |

| Cas d'Utilisation | Supprimer Catégorie |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin supprime une catégorie (et ses audios associés) |

### 5️⃣ Gestion Utilisateurs
| Cas d'Utilisation | Ajouter Utilisateur |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin crée un nouveau compte utilisateur (Admin ou Journaliste) |
| **Étapes** | 1. Menu "Gestion Utilisateurs"<br>2. Cliquer "Ajouter"<br>3. Remplir identifiants<br>4. Définir rôle<br>5. Valider |
| **Postconditions** | Nouvel utilisateur créé |

| Cas d'Utilisation | Modifier Utilisateur |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin modifie les informations d'un utilisateur |

| Cas d'Utilisation | Supprimer Utilisateur |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin supprime un compte utilisateur |

### 6️⃣ Tableau de Bord
| Cas d'Utilisation | Voir Statistiques |
|---|---|
| **Acteur Principal** | Administrateur |
| **Description** | Admin accède au tableau de bord avec les statistiques du système |
| **Données affichées** | - Nombre total d'audios<br>- Nombre de catégories<br>- Activités récentes<br>- Utilisateurs actifs |

### 7️⃣ Téléchargement
| Cas d'Utilisation | Télécharger Audio |
|---|---|
| **Acteur Principal** | Journaliste |
| **Description** | L'utilisateur télécharge un fichier audio (décompression automatique) |
| **Préconditions** | Fichier audio compressé en ZIP |
| **Étapes** | 1. Consulter un audio<br>2. Cliquer "Télécharger"<br>3. Fichier décompressé automatiquement |
| **Postconditions** | Fichier original téléchargé localement |

### 8️⃣ Déconnexion
| Cas d'Utilisation | Se Déconnecter |
|---|---|
| **Acteur Principal** | Utilisateur Authentifié |
| **Description** | L'utilisateur se déconnecte du système |
| **Postconditions** | Session fermée, redirection vers page de login |

---

## Permissions par Rôle

### 👨‍💼 Administrateur
- ✅ Accès complet au tableau de bord
- ✅ Gestion complète des utilisateurs
- ✅ Gestion complète des catégories
- ✅ Gestion complète des audios
- ✅ Consultation des statistiques
- ✅ Téléchargement des audios

### 📰 Journaliste
- ✅ Consultation des catégories
- ✅ Consultation des audios
- ✅ Téléchargement des audios
- ❌ Pas de gestion d'utilisateurs
- ❌ Pas de gestion de catégories
- ❌ Pas de gestion d'audios

---

**Dernière mise à jour:** Janvier 2026
**Version:** 1.0 - Système Complet
