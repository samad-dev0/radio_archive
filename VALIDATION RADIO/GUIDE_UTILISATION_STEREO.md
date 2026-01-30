# 🎙️ Guide Pratique - Visualisation Stéréo

## Vue d'ensemble

La visualisation stéréo de Waveform 2 affiche en temps réel le signal audio enregistré avec **deux canaux distincts**:
- **Haut (Vert clair)**: Canal GAUCHE 🔉
- **Bas (Vert foncé)**: Canal DROIT 🔊

## 📋 Tableau de Diagnostic

### Interprétation des Patterns

| Apparence | Signification | Action Recommandée |
|-----------|---------------|-------------------|
| **Les deux canaux équilibrés et remplis** | Audio stéréo correct | ✅ Valider l'enregistrement |
| **Un canal vide/plat** | Entrée du microphone défaillante | ❌ Vérifier le connexion |
| **Les deux canaux très asymétriques** | Problème de balance stéréo | 🔧 Réajuster les niveaux d'entrée |
| **Barres très hautes rouges/saturation** | Audio trop fort (écrêtage) | 📉 Réduire le gain du microphone |
| **Zones complètement plates** | Silence ou micro coupé | 🔇 Vérifier le micro |
| **Bruit constant sans structure** | Micro défectueux ou mauvaise liaison | 🔌 Vérifier les câbles |

## 🎯 Cas d'Usage Pratiques

### Cas 1: Podcast Stéréo
**Objectif**: Enregistrer deux locuteurs sur des canaux différents

```
Avant enregistrement:
1. Configurer le microphone 1 → Canal Gauche
2. Configurer le microphone 2 → Canal Droit

Pendant enregistrement:
- Waveform 2 doit montrer les deux voix distinctement
- Observer l'équilibre des deux canaux
- Si un micro est trop fort/faible, le voir immédiatement

Après enregistrement:
- Permet d'éditer indépendamment chaque canal
```

### Cas 2: Enregistrement Stéréo Musical
**Objectif**: Capturer un signal stéréo (ex: sortie de mélangeur)

```
En utilisation:
- Vérifier que les fréquences graves et aigus sont bien présentes
- S'assurer qu'une piste n'est pas dominant

Avantage:
- Voir immédiatement si le stéréo est bien "spacialisé"
- Repérer les phases inversées
```

### Cas 3: Enregistrement Mono (Un Seul Canal)
**Objectif**: Utiliser un seul microphone

```
Résultat attendu:
- Un canal rempli (ex: gauche)
- Un canal vide ou très faible (droit)

C'est normal si:
- Vous utilisez un microphone mono
- Vous connectez sur une seule entrée
```

## 🔍 Diagnostic Détaillé des Problèmes

### Problème 1: Un canal est complètement vide

```
Cause probable:
├─ Microphone déconnecté de ce canal
├─ Problème de câble/adaptateur
├─ Entrée audio mute/désactivée
└─ Problème du système d'exploitation

Solution:
1. Vérifier le câble physique
2. Vérifier les paramètres audio du système
3. Tester avec un autre périphérique
4. Redémarrer l'application
```

### Problème 2: Les deux canaux sont identiques

```
Cause probable:
├─ Waveform 2 utilise les mêmes données que Waveform 1
├─ Problème de splitteur de canaux
└─ Microphone mono mappé sur les deux canaux

Solution:
1. Vérifier la source audio (mono vs stéréo)
2. Consulter le code (voir channelSplitter)
3. Tester avec une source stéréo connue
```

### Problème 3: Audio très faible sur les deux canaux

```
Cause probable:
├─ Gain du microphone trop faible
├─ Problème de sensibilité du micro
└─ Mauvaise connexion

Solution:
1. Augmenter le gain/volume du microphone
2. Vérifier dans les paramètres son du système
3. Nettoyer les connecteurs
4. Tester avec un autre microphone
```

## 📊 Exemple: Lecture des Waveforms

### Bon Enregistrement Stéréo ✅
```
┌─────────────────────────────────────────┐
│  ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄   ▄▄▀▀▄ ▄▄▀▀▄     │ ← Canal Gauche
│  ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀     │ ← Ligne centrale
│  ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀     │ ← Canal Droit
└─────────────────────────────────────────┘
Interprétation: Audio stéréo équilibré ✓
```

### Problème: Canal droit vide ❌
```
┌─────────────────────────────────────────┐
│  ▄▄▀▀▄ ▄▄▀▀▄ ▄▄▀▀▄   ▄▄▀▀▄ ▄▄▀▀▄     │ ← Canal Gauche
│  ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀     │ ← Ligne centrale
│  ─────────────────────────────────     │ ← Canal Droit (VIDE)
└─────────────────────────────────────────┘
Interprétation: Problème d'entrée droite ✗
```

### Problème: Saturation/Écrêtage ⚠️
```
┌─────────────────────────────────────────┐
│  ███████████████████████████████████   │ ← Canal Gauche (trop fort)
│  ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀     │ ← Ligne centrale
│  ▀▀▄▄▀ ▀▀▄▄▀ ▀▀▄▄▀   ▀▀▄▄▀ ▀▀▄▄▀     │ ← Canal Droit
└─────────────────────────────────────────┘
Interprétation: Réduire le gain immédiatement ⚠
```

## 🎛️ Contrôles Disponibles

| Bouton | Fonction | Quand l'utiliser |
|--------|----------|------------------|
| 🔴 **Enregistrer** | Démarre l'enregistrement | Pour commencer la capture audio |
| ⏹️ **Arrêter** | Arrête l'enregistrement | Quand l'enregistrement est terminé |
| ▶️ **Lire** | Joue l'enregistrement | Pour vérifier le résultat |
| 🔍+ **Zoom +** | Agrandit le waveform | Pour voir les détails |
| 🔍- **Zoom -** | Réduit le waveform | Pour voir l'ensemble |
| ↔️ **Fit** | Ajuste à la fenêtre | Pour voir le waveform complet |

## 💡 Conseils Pratiques

### Avant d'enregistrer
1. ✅ Tester le microphone (faire un petit test de 5 secondes)
2. ✅ Vérifier que Waveform 2 affiche les deux canaux
3. ✅ Ajuster les niveaux si nécessaire (visible en temps réel)
4. ✅ S'assurer que le son n'est pas saturé (pas de barres rouges constantes)

### Pendant l'enregistrement
1. 👀 Surveiller Waveform 2 continuellement
2. 🔊 Vérifier que les niveaux restent stables
3. ⚠️ Arrêter immédiatement si vous voyez un canal disparaître
4. 📝 Noter les zones problématiques (silence, écrêtage)

### Après l'enregistrement
1. ✔️ Écouter l'enregistrement entièrement
2. ✔️ Comparer avec les waveforms affichés
3. ✔️ Identifier les zones à éditer/couper
4. ✔️ Sauvegarder dans le format approprié

## 🆘 Troubleshooting Rapide

| Problème | Étapes de diagnostic |
|----------|---------------------|
| **Aucun son capturé** | 1. Vérifier micro branché 2. Vérifier volume système 3. Vérifier permissions 4. Redémarrer app |
| **Un canal vide** | 1. Vérifier câble 2. Vérifier paramètres audio 3. Tester avec autre source |
| **Audio trop faible** | 1. Augmenter gain micro 2. Augmenter volume système 3. Vérifier câbles |
| **Audio trop fort/saturation** | 1. Baisser gain micro 2. Baisser volume système 3. Augmenter distance du micro |
| **Pas de visualisation** | 1. Vérifier JavaScript console 2. Vérifier WebAudio API disponible 3. Redémarrer navigateur |

## 📚 Ressources Supplémentaires

- Documentation technique: `STEREO_WAVEFORM_DOCUMENTATION.md`
- Code source: `radio/templates/add_audio.html` (ligne ~1177)
- API Web Audio: MDN Web Docs - Web Audio API

---

**Dernier mise à jour**: 8 janvier 2026  
**Version**: 1.0  
**Support**: Voir documentation technique
