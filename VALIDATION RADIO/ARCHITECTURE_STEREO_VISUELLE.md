# 📊 Architecture Visuelle - Visualisation Stéréo

## 🎯 Vue d'Ensemble du Système

```
┌──────────────────────────────────────────────────────────────────────────┐
│                        SYSTÈME D'ENREGISTREMENT AUDIO                     │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────────┐ │
│  │                     FORMULAIRE ADD_AUDIO.HTML                       │ │
│  │                                                                     │ │
│  │  ┌──────────────────────────────────────────────────────────────┐  │ │
│  │  │              WAVEFORM 1 - Fréquences (Frequency)             │  │ │
│  │  │  ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄   ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄   │  │ │
│  │  │  Barres de fréquences en temps réel                           │  │ │
│  │  └──────────────────────────────────────────────────────────────┘  │ │
│  │                                                                     │ │
│  │  ┌──────────────────────────────────────────────────────────────┐  │ │
│  │  │        WAVEFORM 2 - VISUALISATION STÉRÉO ✨ NOUVEAU         │  │ │
│  │  │                                                              │  │ │
│  │  │    Visualisation Stéréo                                    │  │ │
│  │  │  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓  │  │ │
│  │  │  ┃ ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀  GAUCHE (Vert clair)  ┃  │  │ │
│  │  │  ┃ ────────────────────────────────────────────────────  ┃  │  │ │
│  │  │  ┃ ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀  DROIT (Vert foncé)  ┃  │  │ │
│  │  │  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛  │  │ │
│  │  │                                                              │  │ │
│  │  │  ↑ Gauche           ↓ Droit                                 │  │ │
│  │  └──────────────────────────────────────────────────────────────┘  │ │
│  │                                                                     │ │
│  │  [Enregistrer] [Arrêter] [Lecture] [Zoom+] [Zoom-] [Fit]        │  │ │
│  │                                                                     │ │
│  └─────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

## 🔊 Flux Audio - Web Audio API

```
┌──────────────────────────────────────────────────────────────────────┐
│                         MICROPHONE/ENTRÉE AUDIO                      │
└─────────────────────────┬──────────────────────────────────────────┘
                          │
                          ▼
        ┌─────────────────────────────────┐
        │ MediaStreamAudioSource (source) │  <- Capture du microphone
        │  recordingStream                │
        └────────┬────────────────────────┘
                 │
        ┌────────┴──────────┬──────────┐
        │                   │          │
        ▼                   ▼          ▼
   ┌─────────┐      ┌──────────────┐
   │Analyser │      │Channel Splitter
   │(Global) │      │(2 canaux)    
   └────┬────┘      └──┬──────┬────┘
        │              │      │
        │              ▼      ▼
        │          ┌───────┬────────┐
        │          │       │        │
        │          ▼       ▼        
        │       Left      Right
        │      Analyser  Analyser
        │         │        │
        ▼         ▼        ▼
   [WAVEFORM 1] [WAVEFORM 2 - STÉRÉO]
   (Fréquences) (Gauche + Droit)
```

## 🎨 Rendu du Canvas - Waveform 2 Stéréo

```
AVANT (ancienne version):
┌────────────────────────────────────┐
│ [Même contenu que Waveform 1]      │
│ Juste des barres de fréquences     │
│ Pas de distinction stéréo           │
└────────────────────────────────────┘

APRÈS (nouvelle version):
┌────────────────────────────────────┐
│ Visualisation Stéréo           ✨  │
├────────────────────────────────────┤
│ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄       │
│  Canal GAUCHE (Vert clair)        │
├────────────────────────────────────┤  <- Ligne séparatrice
│ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄       │
│  Canal DROIT (Vert foncé)         │
├────────────────────────────────────┤
│ ↑ Gauche          ↓ Droit          │
└────────────────────────────────────┘
```

## 📐 Dimensions et Proportions

```
Canvas: 800px × 200px
┌─────────────────────────────────────────────┐
│                                             │
│  Hauteur Totale: 200px                      │
│  ├─ Canal Gauche: 0px à 100px               │
│  │  └─ Barres: 0-90px (90% utilisé)        │
│  │                                         │
│  │  Ligne centrale: à 100px                 │
│  │                                         │
│  │  └─ Barres: 110-200px (90% utilisé)     │
│  └─ Canal Droit: 100px à 200px              │
│                                             │
│  Largeur Totale: 800px                      │
│  └─ Largeur barre: (800 / nbFreq) × 2      │
│                                             │
└─────────────────────────────────────────────┘
```

## 🎛️ Fluxogramme de Rendu

```
START
  │
  ▼
┌─────────────────────────────────────┐
│ requestAnimationFrame() appelé       │
│ ~60 fps (60x par seconde)            │
└────────┬────────────────────────────┘
         │
         ▼
    ┌─────────────────────────────────┐
    │ Récupérer données:              │
    │ • analyser.getByteFrequencyData()│
    │ • leftAnalyser (canal 0)         │
    │ • rightAnalyser (canal 1)        │
    └────────┬────────────────────────┘
             │
             ├─────────────────────────────────────────┐
             │                                         │
             ▼                                         ▼
     ┌──────────────────┐              ┌──────────────────────┐
     │ WAVEFORM 1       │              │ WAVEFORM 2 STÉRÉO    │
     ├──────────────────┤              ├──────────────────────┤
     │ 1. Clear canvas  │              │ 1. Clear canvas      │
     │ 2. Gradient bg   │              │ 2. Draw center line  │
     │ 3. Draw bars     │              │ 3. Draw LEFT bars    │
     │ 4. Center line   │              │ 4. Draw RIGHT bars   │
     │ 5. Draw border   │              │ 5. Draw border       │
     └──────────────────┘              └──────────────────────┘
             │                                    │
             └────────────────┬───────────────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │ Display complète │
                     │ de l'enregistrement
                     └────────┬─────────┘
                              │
                              ▼
                      Boucle si recording
                      GOTO requestAnimationFrame
                      SINON: STOP
```

## 🔄 État et Transitions

```
ÉTAT: INITIAL (avant enregistrement)
┌──────────────────────────────────┐
│ Waveform 1 & 2: Vides/Gris       │
│ Boutons: [Record] [✓]            │
│ Canvas: Affichent grille          │
└──────────────────────────────────┘
            │ (Click Record)
            ▼
ÉTAT: ENREGISTREMENT (recording = true)
┌──────────────────────────────────┐
│ Waveform 1: Barres fréquences     │
│ Waveform 2: Gauche + Droit actifs │
│ Boutons: [✗Stop] [✓]             │
│ Timer: Affiche le temps           │
│ Temps réel: ~60fps               │
└──────────────────────────────────┘
            │ (Click Stop)
            ▼
ÉTAT: ENREGISTREMENT TERMINÉ
┌──────────────────────────────────┐
│ Waveform 1 & 2: Figés            │
│ Audio file: Créé en buffer       │
│ Boutons: [Record] [Play] [Edit]  │
│ AudioBuffer: Prêt pour édition   │
└──────────────────────────────────┘
```

## 📊 Exemple: Enregistrement d'une Voix Parlée

### Scénario: "Bonjour, comment allez-vous?"

```
TIMELINE (10 secondes):

0-2s: Silence initial
┌──────────────────────────────┐
│ ▄                            │  <- Canal gauche (peu d'énergie)
│ ─────────────────────────────│  <- Ligne centrale
│ ▄                            │  <- Canal droit (peu d'énergie)
└──────────────────────────────┘

2-3s: "Bonjour" (consonne B → voyelle O)
┌──────────────────────────────┐
│ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    │  <- Pic initial, puis stable
│ ─────────────────────────────│
│ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    │  <- Canal droit (équilibré)
└──────────────────────────────┘

3-3.5s: Légère pause
┌──────────────────────────────┐
│ ▄                            │
│ ─────────────────────────────│
│ ▄                            │
└──────────────────────────────┘

3.5-5s: "comment allez-vous" (longue phrase)
┌──────────────────────────────┐
│ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀  │  <- Plusieurs pics
│ ─────────────────────────────│
│ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀  │  <- Égal au canal gauche
└──────────────────────────────┘

5-10s: Silence à la fin
┌──────────────────────────────┐
│ ▄                            │
│ ─────────────────────────────│
│ ▄                            │
└──────────────────────────────┘

ZONE À COUPER: 0-2s + 5-10s (silences)
ZONE À GARDER: 2-5s (contenu utile)
```

## 🎓 Légende des Symboles

```
┌──────────┐ = Canvas
│ Contenu  │
└──────────┘

▄ = Basse intensité/Silence
▀ = Moyenne intensité
███ = Haute intensité/Pic sonore

─ = Ligne d'axe/Référence
= = Ligne de séparation L/R

▼ = Flux descendant
► = Flux latéral/Connexion

(✓) = Validé/Actif
(✗) = Erreur/Inactif
```

## 🖥️ Intégration dans le DOM

```
<div class="form-container">
    └── <div class="edit-section">
        ├── <h5>Édition Audio</h5>
        ├── <div class="waveform-container">
        │   └── <canvas id="waveformCanvas">
        │       [WAVEFORM 1 - Fréquences]
        │
        └── <div class="waveform-container">
            └── <div> [NEW: Wrapper]
                ├── <div> [Titre: "Visualisation Stéréo"]
                ├── <canvas id="stereoWaveformCanvas">
                │   [WAVEFORM 2 - STÉRÉO]
                └── <div> [Labels: ↑ Gauche | ↓ Droit]
```

## 📈 Évolution de la Complexité

```
V1 (Avant):
┌─────────────────┐
│ Enregistrement  │ -> 1 canvas (fréquences)
│ Simple mono     │    1 visualisation
└─────────────────┘

V2 (Maintenant):  ✨
┌─────────────────┐
│ Enregistrement  │ -> 2 canvas
│ Stéréo avancé   │    2 visualisations
│                 │    2 analyseurs
│                 │    3 nœuds Web Audio
└─────────────────┘

V3 (Futur ?):
┌─────────────────┐
│ Édition         │ -> Waveform complet
│ Complète        │    Spectrogrammme
│ Type Cool Edit  │    Éditeur visual
└─────────────────┘
```

---

**Version**: 1.0  
**Date**: 8 janvier 2026  
**Format**: Diagrammes ASCII-art  
**Compatibilité**: Tous les navigateurs modernes (Chrome, Firefox, Safari, Edge)
