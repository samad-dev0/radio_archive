# Documentation - Visualisation Stéréo du Waveform

## 🎵 Description Générale

Une nouvelle visualisation **stéréo en temps réel** a été ajoutée au formulaire d'ajout d'audio (`add_audio.html`). Lors d'un enregistrement, la "Waveform 2" affiche maintenant les deux canaux audio de manière distincte.

## 📊 Structure de la Visualisation

### Waveform 1 (Haut)
- **Type**: Visualisation de fréquences
- **Fonction**: Affiche les fréquences en temps réel sous forme de barres colorées
- **Utilité**: Permet de visualiser la richesse spectrale du signal audio

### Waveform 2 (Bas) - NOUVEAU ✨
- **Type**: Visualisation stéréo
- **Canal Supérieur (Vert clair)**: Canal Gauche
- **Canal Inférieur (Vert foncé)**: Canal Droit
- **Séparation**: Ligne grise centrale pour distinguer les deux canaux

## 🎯 Rôles et Utilités

### 1. **Visualiser le contenu audio enregistré**
   - Les deux canaux sont affichés en temps réel pendant l'enregistrement
   - Permet de vérifier immédiatement la qualité de l'enregistrement

### 2. **Canal supérieur = Canal gauche**
   - Affiche les fréquences du microphone/entrée gauche
   - Couleur: Vert clair (#28a745)
   - Position: Moitié supérieure du canvas

### 3. **Canal inférieur = Canal droit**
   - Affiche les fréquences du microphone/entrée droit
   - Couleur: Vert foncé (#1e7e34)
   - Position: Moitié inférieure du canvas

## 🔍 Fonctionnalités Principales

### Repérer les zones de silence
- Les zones sans barres (plates) indiquent le silence
- Les zones avec peu de barres indiquent un audio faible
- Très utile pour identifier les pauses dans l'enregistrement

### Identifier les pics sonores
- Les barres hautes indiquent les pics sonores
- La couleur change en fonction de l'intensité
- Permet de repérer les zones d'écrêtage potentiel

### Synchroniser les deux canaux
- Permet de vérifier que les deux canaux sont équilibrés
- Utile pour détecter un problème d'une entrée
- Aide à identifier les problèmes de stéréo

### Couper précisément
- Permet d'identifier les zones exactes à couper/éditer
- Voir visuellement où commence et finit un son

## 🛠️ Détails Techniques

### Architecture du code

```javascript
// Création du splitter pour les canaux
const channelSplitter = audioContext.createChannelSplitter(2);

// Analyseurs séparés pour chaque canal
const leftAnalyser = audioContext.createAnalyser();
const rightAnalyser = audioContext.createAnalyser();

// Connexion des nœuds
sourceNode.connect(channelSplitter);
channelSplitter.connect(leftAnalyser, 0);  // Canal gauche
channelSplitter.connect(rightAnalyser, 1); // Canal droit
```

### Rendu du Canvas

1. **Fond**: #f8f9fa (gris très clair)
2. **Ligne centrale**: Ligne grise pour séparation visuelle
3. **Canal gauche**: Barres vertes claires (0-50% hauteur)
4. **Canal droit**: Barres vertes foncées (50-100% hauteur)
5. **Bordure**: Vert (#28a745) pour cohérence visuelle

## 📝 Améliorations Apportées

### Avant
- Waveform 2 était identique à Waveform 1
- Pas de visualisation stéréo pendant l'enregistrement
- Impossible de vérifier l'équilibre des deux canaux en temps réel

### Après
- ✅ Visualisation stéréo complète
- ✅ Canal gauche et droit distincts
- ✅ Rendu en temps réel pendant l'enregistrement
- ✅ Identification facile des problèmes de canal
- ✅ Labels clairs (Gauche/Droit)
- ✅ Code modulaire et maintenable

## 🎨 Codage Couleurs

| Élément | Couleur | Code | Signification |
|---------|---------|------|--------------|
| Canal Gauche | Vert Clair | #28a745 | Audio gauche |
| Canal Droit | Vert Foncé | #1e7e34 | Audio droit |
| Ligne centrale | Gris | #ddd | Séparation visuelle |
| Fond | Gris très clair | #f8f9fa | Arrière-plan |
| Bordure | Vert | #28a745 | Délimitation |

## 🚀 Utilisation

1. **Démarrer l'enregistrement** en cliquant sur le bouton rouge "Enregistrer"
2. **Observer les deux canaux** dans Waveform 2 en temps réel
3. **Identifier les problèmes**:
   - Un canal vide = problème de microphone/entrée
   - Asymétrie importante = problème d'équilibre stéréo
   - Zones plates = silence ou problème de transmission
4. **Arrêter l'enregistrement** quand terminé

## 📚 Références Audio Stéréo

- **Stéréo**: Deux canaux audio indépendants (gauche et droit)
- **Fréquence**: Nombre d'oscillations par seconde (Hz)
- **Barre fréquentielle**: Hauteur proportionnelle à l'intensité de cette fréquence
- **Pics**: Moments de forte intensité sonore

## 🔧 Maintenance et Évolutions Futures

### Code à modifier si besoin
- Fichier: `radio/templates/add_audio.html`
- Fonction: `visualizeRecordingWaveform(analyser)`
- Canvas ID: `stereoWaveformCanvas`

### Possibilités d'évolution
1. Ajouter un sélecteur de mode de visualisation
2. Implémenter l'affichage des waveforms complètes (comme Cool Edit Pro)
3. Ajouter des marqueurs de temps
4. Implémenter l'édition visuelle directement sur le canvas
5. Ajouter un spectrogramme 3D
6. Export des données d'onde en images

---

**Date**: 8 janvier 2026
**Statut**: ✅ Implémentation complète
**Teste**: À tester en enregistrement réel
