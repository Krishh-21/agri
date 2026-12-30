// Fields Management Page
document.addEventListener('DOMContentLoaded', () => {
    const addFieldBtn = document.getElementById('addFieldBtn');
    const fieldModal = document.getElementById('fieldModal');
    const fieldForm = document.getElementById('fieldForm');
    const fieldsList = document.getElementById('fieldsList');
    const closeModal = document.querySelector('.close');

    // Load fields on page load
    loadFields();

    // Open modal
    if (addFieldBtn) {
        addFieldBtn.addEventListener('click', () => {
            fieldModal.style.display = 'block';
        });
    }

    // Close modal
    if (closeModal) {
        closeModal.addEventListener('click', () => {
            fieldModal.style.display = 'none';
        });
    }

    window.addEventListener('click', (e) => {
        if (e.target === fieldModal) {
            fieldModal.style.display = 'none';
        }
    });

    // Form submission
    if (fieldForm) {
        fieldForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            const fieldData = {
                name: document.getElementById('fieldName').value,
                area_acres: parseFloat(document.getElementById('fieldArea').value),
                soil_ph: document.getElementById('fieldPh').value ? parseFloat(document.getElementById('fieldPh').value) : null,
                nitrogen: document.getElementById('fieldNitrogen').value ? parseFloat(document.getElementById('fieldNitrogen').value) : null,
                phosphorus: document.getElementById('fieldPhosphorus').value ? parseFloat(document.getElementById('fieldPhosphorus').value) : null,
                potassium: document.getElementById('fieldPotassium').value ? parseFloat(document.getElementById('fieldPotassium').value) : null,
                temperature: document.getElementById('fieldTemperature').value ? parseFloat(document.getElementById('fieldTemperature').value) : null,
                humidity: document.getElementById('fieldHumidity').value ? parseFloat(document.getElementById('fieldHumidity').value) : null,
                rainfall: document.getElementById('fieldRainfall').value ? parseFloat(document.getElementById('fieldRainfall').value) : null,
            };

            try {
                await api.createField(fieldData);
                fieldModal.style.display = 'none';
                fieldForm.reset();
                loadFields();
            } catch (error) {
                alert('Failed to create field: ' + error.message);
            }
        });
    }

    async function loadFields() {
        try {
            const fields = await api.getFields();
            displayFields(fields);
        } catch (error) {
            console.error('Failed to load fields:', error);
            fieldsList.innerHTML = '<p>Failed to load fields. Please try again later.</p>';
        }
    }

    function displayFields(fields) {
        if (!fields || fields.length === 0) {
            fieldsList.innerHTML = '<p>No fields yet. Add your first field to get started!</p>';
            return;
        }

        fieldsList.innerHTML = fields.map(field => `
            <div class="field-card">
                <div class="field-header">
                    <div class="field-name">${field.name}</div>
                    <div class="field-actions">
                        <button class="btn btn-primary btn-small" onclick="getFieldRecommendation(${field.id})">
                            Get Recommendation
                        </button>
                        <button class="btn btn-secondary btn-small" onclick="viewFieldDetails(${field.id})">
                            View Details
                        </button>
                    </div>
                </div>
                <div class="result-item">
                    <span class="result-label">Area:</span>
                    <span class="result-value">${field.area_acres} acres</span>
                </div>
                ${field.soil_ph ? `
                    <div class="result-item">
                        <span class="result-label">pH:</span>
                        <span class="result-value">${field.soil_ph}</span>
                    </div>
                ` : ''}
                ${field.nitrogen ? `
                    <div class="result-item">
                        <span class="result-label">N-P-K:</span>
                        <span class="result-value">${field.nitrogen}-${field.phosphorus || 0}-${field.potassium || 0}</span>
                    </div>
                ` : ''}
            </div>
        `).join('');
    }

    // Global function for recommendations
    window.getFieldRecommendation = async function(fieldId) {
        try {
            const recommendation = await api.getFieldRecommendation(fieldId);
            alert(`Recommended Crop: ${recommendation.crop_name}\nExpected Income: ₹${recommendation.expected_income.toLocaleString('en-IN')}/acre`);
        } catch (error) {
            alert('Failed to get recommendation: ' + error.message);
        }
    };

    // View field details with notes and photos
    window.viewFieldDetails = async function(fieldId) {
        try {
            // Create modal for field details
            const modal = document.createElement('div');
            modal.className = 'modal';
            modal.style.display = 'block';
            modal.innerHTML = `
                <div class="modal-content" style="max-width: 800px;">
                    <span class="close" onclick="this.closest('.modal').remove()">&times;</span>
                    <h2>Field Details</h2>
                    <div id="fieldDetailsContent">
                        <p>Loading...</p>
                    </div>
                </div>
            `;
            document.body.appendChild(modal);

            // Load notes and photos
            const [notes, photos] = await Promise.all([
                api.getFieldNotes(fieldId).catch(() => []),
                api.getFieldPhotos(fieldId).catch(() => [])
            ]);

            const content = document.getElementById('fieldDetailsContent');
            content.innerHTML = `
                <div class="field-details-tabs">
                    <button class="tab-btn active" onclick="showTab('notes')">📝 Notes</button>
                    <button class="tab-btn" onclick="showTab('photos')">📷 Photos</button>
                </div>
                <div id="notesTab" class="tab-content active">
                    <h3>Field Notes</h3>
                    <button class="btn btn-primary" onclick="addFieldNote(${fieldId})">+ Add Note</button>
                    <div id="notesList" class="notes-list">
                        ${notes.length > 0 ? notes.map(note => `
                            <div class="note-item">
                                <h4>${note.title}</h4>
                                <p>${note.content}</p>
                                <small>${new Date(note.note_date).toLocaleDateString()}</small>
                            </div>
                        `).join('') : '<p>No notes yet</p>'}
                    </div>
                </div>
                <div id="photosTab" class="tab-content" style="display: none;">
                    <h3>Field Photos</h3>
                    <input type="file" id="photoUpload" accept="image/*" style="display: none;" onchange="uploadFieldPhoto(${fieldId}, this.files[0])">
                    <button class="btn btn-primary" onclick="document.getElementById('photoUpload').click()">+ Upload Photo</button>
                    <div id="photosList" class="photos-grid">
                        ${photos.length > 0 ? photos.map(photo => `
                            <div class="photo-item">
                                <img src="http://localhost:8000${photo.photo_url}" alt="${photo.caption || 'Field photo'}" style="width: 100%; border-radius: 8px;">
                                <p>${photo.caption || 'No caption'}</p>
                                <small>${new Date(photo.photo_date).toLocaleDateString()}</small>
                            </div>
                        `).join('') : '<p>No photos yet</p>'}
                    </div>
                </div>
            `;
        } catch (error) {
            console.error('Failed to load field details:', error);
            showToast('Failed to load field details', 'error');
        }
    };

    function showTab(tabName) {
        document.querySelectorAll('.tab-content').forEach(tab => tab.style.display = 'none');
        document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
        document.getElementById(tabName + 'Tab').style.display = 'block';
        event.target.classList.add('active');
    }

    async function addFieldNote(fieldId) {
        const title = prompt('Note title:');
        if (!title) return;
        const content = prompt('Note content:');
        if (!content) return;

        try {
            await api.createFieldNote({
                field_id: fieldId,
                title: title,
                content: content,
                note_date: new Date().toISOString()
            });
            showToast('Note added successfully', 'success');
            window.viewFieldDetails(fieldId);
        } catch (error) {
            showToast('Failed to add note', 'error');
        }
    }

    async function uploadFieldPhoto(fieldId, file) {
        if (!file) return;
        try {
            await api.uploadFieldPhoto(fieldId, file);
            showToast('Photo uploaded successfully', 'success');
            window.viewFieldDetails(fieldId);
        } catch (error) {
            showToast('Failed to upload photo', 'error');
        }
    }
});

