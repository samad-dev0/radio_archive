// Audio Editor initialization for add_audio.html
console.log('📦 Loading audio-editor-init.js...');

// DO NOT declare audioEditor - it's already declared in add_audio.html
// We just need to initialize it

// Wait for DOM to be fully ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeAudioEditor);
} else {
    // DOM is already loaded
    setTimeout(initializeAudioEditor, 100);
}

function initializeAudioEditor() {
    console.log('🚀 Initializing AudioEditor...');
    
    // Check if AudioEditor class exists
    if (typeof AudioEditor === 'undefined') {
        console.error('❌ AudioEditor class not found!');
        return;
    }
    
    // Check if audioEditor is already initialized (should be done in add_audio.html)
    if (typeof audioEditor !== 'undefined' && audioEditor !== null) {
        console.log('✅ AudioEditor already initialized by add_audio.html');
        return;
    }
    
    console.log('⚠️ AudioEditor not initialized yet. This should be done in add_audio.html');
    
    // Verify waveform canvas exists
    const canvas = document.getElementById('waveformCanvas');
    if (canvas) {
        console.log('✅ Waveform canvas found');
    } else {
        console.warn('⚠️ Waveform canvas NOT found');
    }
    
    // Check all audio buttons
    const buttonIds = [
        'zoomInBtn', 'zoomOutBtn', 'fitToViewBtn',
        'playStopBtn', 'recordBtn', 'stopBtn',
        'selectAllBtn', 'clearSelectionBtn',
        'goToStartBtn', 'rewindBtn', 'playLoopBtn', 'fastForwardBtn', 'goToEndBtn',
        'cutBtn', 'copyBtn', 'pasteBtn', 'deleteBtn', 'undoBtn', 'redoBtn',
        'fadeInBtn', 'fadeOutBtn', 'normalizeBtn',
        'amplifySlider'
    ];
    
    let foundCount = 0;
    let missingCount = 0;
    
    buttonIds.forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            foundCount++;
            console.log(`✅ Found: #${id}`);
        } else {
            missingCount++;
            console.warn(`❌ Missing: #${id}`);
        }
    });
    
    console.log(`\n📊 Button Status: ${foundCount}/${buttonIds.length} found`);
    if (missingCount > 0) {
        console.error(`⚠️ ${missingCount} button(s) are missing from the DOM!`);
    }
}

// Monitor for JavaScript errors
window.addEventListener('error', function(event) {
    console.error('🔴 Runtime Error:', {
        message: event.message,
        source: event.filename,
        line: event.lineno,
        column: event.colno
    });
});

// Monitor for unhandled promise rejections
window.addEventListener('unhandledrejection', function(event) {
    console.error('🔴 Unhandled Promise Rejection:', event.reason);
});

console.log('✅ audio-editor-init.js loaded successfully');
