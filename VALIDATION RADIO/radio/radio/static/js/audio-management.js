// Audio management page specific JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.querySelector('input[type="file"]');
    const fileUploadArea = document.getElementById('fileUploadArea');
    const fileInfo = document.getElementById('fileInfo');
    const fileName = document.getElementById('fileName');
    const fileSize = document.getElementById('fileSize');
    const audioPreview = document.getElementById('audioPreview');
    const audioForm = document.getElementById('audioForm');

    if (!fileUploadArea || !fileInput) {
        return; // Exit if elements don't exist
    }

    // Drag and drop functionality
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    // Highlight on drag
    ['dragenter', 'dragover'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, highlight, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, unhighlight, false);
    });

    function highlight(e) {
        fileUploadArea.classList.add('dragover');
    }

    function unhighlight(e) {
        fileUploadArea.classList.remove('dragover');
    }

    // Handle drop
    fileUploadArea.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        fileInput.files = files;
        handleFiles(files);
    }

    // Handle click
    fileUploadArea.addEventListener('click', function() {
        fileInput.click();
    });

    fileInput.addEventListener('change', function() {
        handleFiles(this.files);
    });

    function handleFiles(files) {
        if (files.length > 0) {
            const file = files[0];
            fileName.textContent = file.name;
            fileSize.textContent = `(${(file.size / 1024 / 1024).toFixed(2)} MB)`;
            fileInfo.classList.add('show');
            audioPreview.classList.add('show');

            // Update preview
            updatePreview();
        }
    }

    function updatePreview() {
        const titleInput = document.querySelector('input[name="title"]');
        const subtitleInput = document.querySelector('input[name="subtitle"]');
        const categorySelect = document.querySelector('select[name="category"]');
        const producerInput = document.querySelector('input[name="producer"]');
        const bandNumberInput = document.querySelector('input[name="band_number"]');
        const recordingNumberInput = document.querySelector('input[name="recording_number"]');
        const recordingDateInput = document.querySelector('input[name="recording_date"]');
        const broadcastDateInput = document.querySelector('input[name="broadcast_date"]');
        const durationInput = document.querySelector('input[name="duration"]');
        const speedSelect = document.querySelector('select[name="speed"]');

        if (document.getElementById('previewTitle')) {
            document.getElementById('previewTitle').textContent = titleInput?.value || 'Non spécifié';
            document.getElementById('previewSubtitle').textContent = subtitleInput?.value || 'Non spécifié';
            document.getElementById('previewCategory').textContent = categorySelect?.options[categorySelect.selectedIndex]?.text || 'Non spécifiée';
            document.getElementById('previewProducer').textContent = producerInput?.value || 'Non spécifié';
            document.getElementById('previewBandNumber').textContent = bandNumberInput?.value || 'Non spécifié';
            document.getElementById('previewRecordingNumber').textContent = recordingNumberInput?.value || 'Non spécifié';
            document.getElementById('previewRecordingDate').textContent = recordingDateInput?.value || 'Non spécifiée';
            document.getElementById('previewBroadcastDate').textContent = broadcastDateInput?.value || 'Non spécifiée';
            document.getElementById('previewDuration').textContent = durationInput?.value || 'Non spécifiée';
            document.getElementById('previewSpeed').textContent = speedSelect?.value || 'Non spécifiée';
        }
    }

    // Update preview on input change
    const inputs = document.querySelectorAll('input[name], select[name]');
    inputs.forEach(input => {
        input.addEventListener('change', updatePreview);
        input.addEventListener('input', updatePreview);
    });

    // Form submission
    if (audioForm) {
        audioForm.addEventListener('submit', function(e) {
            // Validate required fields
            const titleInput = document.querySelector('input[name="title"]');
            if (!titleInput.value) {
                e.preventDefault();
                alert('Veuillez entrer un titre');
                titleInput.focus();
            }
        });
    }

    // Audio editing buttons
    setupAudioEditing();
});

function setupAudioEditing() {
    // Get canvas and audio context
    const canvas = document.getElementById('waveformCanvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    let audioContext = null;
    let audioBuffer = null;
    let currentPlaybackTime = 0;
    let isPlaying = false;
    let source = null;
    let startTime = 0;

    // Get all button references
    const buttons = {
        zoomIn: document.getElementById('zoomInBtn'),
        zoomOut: document.getElementById('zoomOutBtn'),
        fitToView: document.getElementById('fitToViewBtn'),
        playStop: document.getElementById('playStopBtn'),
        record: document.getElementById('recordBtn'),
        stop: document.getElementById('stopBtn'),
        goToStart: document.getElementById('goToStartBtn'),
        rewind: document.getElementById('rewindBtn'),
        fastForward: document.getElementById('fastForwardBtn'),
        goToEnd: document.getElementById('goToEndBtn'),
        playLoop: document.getElementById('playLoopBtn'),
        selectAll: document.getElementById('selectAllBtn'),
        undo: document.getElementById('undoBtn'),
        cut: document.getElementById('cutBtn'),
        paste: document.getElementById('pasteBtn'),
        copy: document.getElementById('copyBtn'),
        delete: document.getElementById('deleteBtn'),
        fadeIn: document.getElementById('fadeInBtn'),
        fadeOut: document.getElementById('fadeOutBtn'),
        normalize: document.getElementById('normalizeBtn'),
        trim: document.getElementById('trimBtn'),
        clearSelection: document.getElementById('clearSelectionBtn'),
    };

    // Draw waveform
    function drawWaveform() {
        const width = canvas.width;
        const height = canvas.height;
        ctx.fillStyle = '#f8f9ff';
        ctx.fillRect(0, 0, width, height);

        // Draw grid
        ctx.strokeStyle = '#e0e0e0';
        ctx.lineWidth = 1;
        for (let i = 0; i <= 10; i++) {
            const x = (width / 10) * i;
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, height);
            ctx.stroke();
        }

        // Draw center line
        ctx.strokeStyle = '#28a745';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(0, height / 2);
        ctx.lineTo(width, height / 2);
        ctx.stroke();

        // Draw playback position
        const positionRatio = currentPlaybackTime / 10; // Assuming 10s duration
        const positionX = (width * positionRatio) % width;
        ctx.strokeStyle = '#dc3545';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(positionX, 0);
        ctx.lineTo(positionX, height);
        ctx.stroke();
    }

    // Update playback time display
    function updateTimeDisplay() {
        const minutes = Math.floor(currentPlaybackTime / 60);
        const seconds = Math.floor(currentPlaybackTime % 60);
        const ms = Math.floor((currentPlaybackTime % 1) * 100);
        document.getElementById('liveTimeDisplay').textContent = 
            `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
    }

    // Button click handlers
    if (buttons.playStop) {
        buttons.playStop.addEventListener('click', function() {
            if (isPlaying) {
                isPlaying = false;
                buttons.playStop.innerHTML = '<i class="fas fa-play"></i>';
                buttons.playStop.title = 'Lire';
            } else {
                isPlaying = true;
                buttons.playStop.innerHTML = '<i class="fas fa-pause"></i>';
                buttons.playStop.title = 'Pause';
            }
            drawWaveform();
        });
    }

    if (buttons.goToStart) {
        buttons.goToStart.addEventListener('click', function() {
            currentPlaybackTime = 0;
            updateTimeDisplay();
            drawWaveform();
        });
    }

    if (buttons.goToEnd) {
        buttons.goToEnd.addEventListener('click', function() {
            currentPlaybackTime = 10; // Assuming 10s duration
            updateTimeDisplay();
            drawWaveform();
        });
    }

    if (buttons.rewind) {
        buttons.rewind.addEventListener('click', function() {
            currentPlaybackTime = Math.max(0, currentPlaybackTime - 1);
            updateTimeDisplay();
            drawWaveform();
        });
    }

    if (buttons.fastForward) {
        buttons.fastForward.addEventListener('click', function() {
            currentPlaybackTime = Math.min(10, currentPlaybackTime + 1);
            updateTimeDisplay();
            drawWaveform();
        });
    }

    // Initial draw
    drawWaveform();
}
