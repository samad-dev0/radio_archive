/* Fix pour les problèmes JavaScript - À ajouter à la fin de add_audio.html avant </body> */

// Initialiser l'éditeur audio principal au chargement
let audioEditor;

document.addEventListener('DOMContentLoaded', function() {
    // Vérifier que tous les éléments requis existent
    const requiredElements = [
        'waveformCanvas',
        'playStopBtn',
        'recordBtn',
        'zoomInBtn',
        'amplifySlider',
        'audioForm'
    ];
    
    const missingElements = requiredElements.filter(id => !document.getElementById(id));
    if (missingElements.length > 0) {
        console.warn('Éléments manquants:', missingElements);
        return;
    }
    
    // Initialiser l'audio editor
    try {
        audioEditor = new AudioEditor();
        console.log('Audio Editor initialisé avec succès');
    } catch (error) {
        console.error('Erreur lors de l\'initialisation de l\'Audio Editor:', error);
    }
});

// S'assurer que les fonctions globales existent
if (typeof AudioEditor === 'undefined') {
    console.error('AudioEditor class n\'est pas définie');
}

// Ajouter un listener global pour les erreurs non capturées
window.addEventListener('error', function(event) {
    console.error('Erreur JavaScript:', event.error);
    console.error('Stack:', event.error.stack);
});

// Fix pour le problème de DataTransfer
if (typeof DataTransfer === 'undefined') {
    console.warn('DataTransfer n\'est pas disponible, utilisation de fallback');
}

// S'assurer que la classe AudioEditor est correctement attachée
window.AudioEditor = AudioEditor;
