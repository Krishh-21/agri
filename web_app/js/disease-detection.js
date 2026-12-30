// Disease Detection Page
document.addEventListener('DOMContentLoaded', async () => {
    await loadFields();
    await loadDetectionHistory();
    setupImageUpload();
    setupForm();
});

let selectedImage = null;

function setupImageUpload() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('imageUpload');
    const imagePreview = document.getElementById('imagePreview');
    const uploadPlaceholder = uploadArea.querySelector('.upload-placeholder');

    // Click to upload
    uploadArea.addEventListener('click', () => fileInput.click());

    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = 'var(--primary-color)';
        uploadArea.style.backgroundColor = 'rgba(46, 125, 50, 0.05)';
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = 'var(--border-color)';
        uploadArea.style.backgroundColor = 'transparent';
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = 'var(--border-color)';
        uploadArea.style.backgroundColor = 'transparent';
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileSelect(files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileSelect(e.target.files[0]);
        }
    });

    function handleFileSelect(file) {
        if (!file.type.startsWith('image/')) {
            showToast('Please select an image file', 'error');
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            showToast('Image size must be less than 10MB', 'error');
            return;
        }

        selectedImage = file;
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            imagePreview.style.display = 'block';
            uploadPlaceholder.style.display = 'none';
        };
        reader.readAsDataURL(file);
    }
}

async function loadFields() {
    try {
        const fields = await api.getFields();
        const fieldSelect = document.getElementById('fieldSelect');
        
        fieldSelect.innerHTML = '<option value="">Select Field</option>';
        fields.forEach(field => {
            const option = document.createElement('option');
            option.value = field.id;
            option.textContent = `${field.name} (${field.area_hectares} ha)`;
            fieldSelect.appendChild(option);
        });
    } catch (error) {
        console.error('Failed to load fields:', error);
    }
}

function setupForm() {
    const form = document.getElementById('detectionForm');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const cropName = document.getElementById('cropName').value;
        const fieldId = document.getElementById('fieldSelect').value;
        
        if (!cropName) {
            showToast('Please select a crop', 'error');
            return;
        }

        if (!selectedImage) {
            showToast('Please upload an image', 'error');
            return;
        }

        const detectBtn = document.getElementById('detectBtn');
        const originalText = detectBtn.innerHTML;
        detectBtn.disabled = true;
        detectBtn.innerHTML = '<span class="spinner"></span> Detecting...';

        try {
            const formData = new FormData();
            formData.append('file', selectedImage);
            formData.append('crop_name', cropName);
            if (fieldId) formData.append('field_id', fieldId);

            const token = localStorage.getItem('token');
            const API_BASE_URL = 'http://localhost:8000';
            
            const response = await fetch(`${API_BASE_URL}/api/v1/disease-detection/detect`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${token}`
                },
                body: formData
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Detection failed');
            }

            const result = await response.json();
            displayResults(result);
            showToast('Disease detection completed!', 'success');
            
            // Reload history
            await loadDetectionHistory();
            
        } catch (error) {
            console.error('Detection error:', error);
            showToast(error.message || 'Failed to detect disease', 'error');
        } finally {
            detectBtn.disabled = false;
            detectBtn.innerHTML = originalText;
        }
    });
}

function displayResults(result) {
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');
    
    const imageUrl = result.image_url.startsWith('http') 
        ? result.image_url 
        : `http://localhost:8000${result.image_url}`;
    
    let html = `
        <div class="detection-result">
            <div class="result-image">
                <img src="${imageUrl}" alt="Detected crop" style="max-width: 100%; border-radius: 8px;">
            </div>
            
            <div class="result-details" style="margin-top: 1.5rem;">
    `;
    
    if (result.detected_disease) {
        const severityColors = {
            'mild': '#4caf50',
            'moderate': '#ff9800',
            'severe': '#f44336'
        };
        
        html += `
            <div class="alert" style="background: ${severityColors[result.severity] || '#ff9800'}15; border-left: 4px solid ${severityColors[result.severity] || '#ff9800'}; padding: 1rem; margin-bottom: 1rem; border-radius: 4px;">
                <h3 style="margin: 0 0 0.5rem 0; color: ${severityColors[result.severity] || '#ff9800'};">
                    ${result.detected_disease}
                </h3>
                <p style="margin: 0;">
                    <strong>Confidence:</strong> ${(result.confidence * 100).toFixed(1)}% | 
                    <strong>Severity:</strong> <span style="text-transform: capitalize;">${result.severity}</span>
                </p>
            </div>
        `;
        
        if (result.recommendations) {
            // Format recommendations with better styling
            const formattedRecs = result.recommendations
                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                .replace(/\n\n/g, '</p><p>')
                .replace(/\n/g, '<br>');
            
            html += `
                <div class="recommendations" style="background: #f5f5f5; padding: 1.5rem; border-radius: 8px; margin-top: 1rem;">
                    <h4 style="margin-top: 0; color: var(--primary-color);">📋 Detailed Recommendations</h4>
                    <div style="line-height: 1.8; color: var(--text-color);"><p>${formattedRecs}</p></div>
                </div>
            `;
        }
    } else {
        html += `
            <div class="alert" style="background: #4caf5015; border-left: 4px solid #4caf50; padding: 1rem; border-radius: 4px;">
                <p style="margin: 0;">✅ No disease detected. Your crop appears healthy!</p>
            </div>
        `;
    }
    
    html += `
            </div>
        </div>
    `;
    
    resultsContent.innerHTML = html;
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

async function loadDetectionHistory() {
    try {
        const history = await api.getDiseaseDetectionHistory();
        const historyContent = document.getElementById('historyContent');
        
        if (history.length === 0) {
            historyContent.innerHTML = '<p>No detection history found. Upload an image to get started!</p>';
            return;
        }
        
        let html = '<div class="history-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1.5rem;">';
        
        history.forEach(detection => {
            const imageUrl = detection.image_url.startsWith('http') 
                ? detection.image_url 
                : `http://localhost:8000${detection.image_url}`;
            
            const date = new Date(detection.detected_at).toLocaleDateString();
            
            html += `
                <div class="history-card" style="border: 1px solid var(--border-color); border-radius: 8px; padding: 1rem; background: white;">
                    <img src="${imageUrl}" alt="Detection" style="width: 100%; height: 200px; object-fit: cover; border-radius: 4px; margin-bottom: 0.5rem;">
                    <h4 style="margin: 0.5rem 0;">${detection.crop_name}</h4>
                    ${detection.detected_disease ? `
                        <p style="margin: 0.5rem 0; color: var(--error-color); font-weight: 600;">
                            ${detection.detected_disease}
                        </p>
                        <p style="margin: 0; font-size: 0.9rem; color: var(--text-light);">
                            Confidence: ${(detection.confidence * 100).toFixed(1)}% | 
                            Severity: ${detection.severity || 'N/A'}
                        </p>
                    ` : '<p style="margin: 0.5rem 0; color: var(--success-color);">✅ Healthy</p>'}
                    <p style="margin: 0.5rem 0 0 0; font-size: 0.85rem; color: var(--text-muted);">${date}</p>
                </div>
            `;
        });
        
        html += '</div>';
        historyContent.innerHTML = html;
        
    } catch (error) {
        console.error('Failed to load detection history:', error);
        document.getElementById('historyContent').innerHTML = '<p>Failed to load detection history.</p>';
    }
}

// Add API methods
if (typeof api !== 'undefined') {
    api.getDiseaseDetectionHistory = async function(cropName = null, fieldId = null) {
        const params = new URLSearchParams();
        if (cropName) params.append('crop_name', cropName);
        if (fieldId) params.append('field_id', fieldId);
        const query = params.toString();
        return this.request(`/api/v1/disease-detection/history${query ? '?' + query : ''}`);
    };
}

