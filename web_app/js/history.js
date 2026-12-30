// History Page
let fields = [];
let currentHistory = [];

document.addEventListener('DOMContentLoaded', async () => {
    await loadFields();
    await loadHistory();
    await loadSummary();
    
    document.getElementById('addHistoryBtn').addEventListener('click', () => {
        document.getElementById('historyModal').style.display = 'block';
    });
    
    document.getElementById('historyForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await saveHistory();
    });
});

async function loadFields() {
    try {
        fields = await api.getFields();
        const fieldSelect = document.getElementById('historyFieldId');
        const fieldFilter = document.getElementById('fieldFilter');
        
        fields.forEach(field => {
            const option1 = document.createElement('option');
            option1.value = field.id;
            option1.textContent = field.name;
            fieldSelect.appendChild(option1);
            
            const option2 = document.createElement('option');
            option2.value = field.id;
            option2.textContent = field.name;
            fieldFilter.appendChild(option2);
        });
    } catch (error) {
        console.error('Failed to load fields:', error);
    }
}

async function loadHistory(fieldId = null, year = null) {
    try {
        currentHistory = await api.getCropHistory(fieldId, year);
        displayHistory(currentHistory);
    } catch (error) {
        console.error('Failed to load history:', error);
        showToast('Failed to load history', 'error');
    }
}

async function loadSummary() {
    try {
        const summary = await api.getHistorySummary();
        displaySummary(summary);
    } catch (error) {
        console.error('Failed to load summary:', error);
    }
}

function displaySummary(summary) {
    const summaryStats = document.getElementById('summaryStats');
    summaryStats.innerHTML = `
        <div class="stat-card">
            <div class="stat-icon">📊</div>
            <div class="stat-content">
                <div class="stat-value">${summary.total_records || 0}</div>
                <div class="stat-label">Total Records</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">💰</div>
            <div class="stat-content">
                <div class="stat-value">₹${(summary.total_income || 0).toLocaleString('en-IN')}</div>
                <div class="stat-label">Total Income</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">🌾</div>
            <div class="stat-content">
                <div class="stat-value">${(summary.total_yield || 0).toFixed(1)}</div>
                <div class="stat-label">Total Yield (kg)</div>
            </div>
        </div>
    `;
}

function displayHistory(history) {
    const historyList = document.getElementById('historyList');
    if (!history || history.length === 0) {
        historyList.innerHTML = '<p>No history records yet. Add your first record!</p>';
        return;
    }

    historyList.innerHTML = history.map(record => {
        const plantingDate = record.planting_date ? new Date(record.planting_date).toLocaleDateString() : 'N/A';
        const harvestDate = record.harvest_date ? new Date(record.harvest_date).toLocaleDateString() : 'Not harvested';
        const actualIncome = record.actual_income || 0;
        const predictedIncome = record.predicted_income || 0;
        
        return `
            <div class="history-card">
                <div class="history-header">
                    <h3>${record.crop_name}</h3>
                    <span class="history-badge">${record.season || 'N/A'}</span>
                </div>
                <div class="history-details">
                    <div class="detail-item">
                        <span class="detail-label">Field:</span>
                        <span class="detail-value">${getFieldName(record.field_id)}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Planting:</span>
                        <span class="detail-value">${plantingDate}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Harvest:</span>
                        <span class="detail-value">${harvestDate}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Yield:</span>
                        <span class="detail-value">${record.actual_yield || record.predicted_yield || 'N/A'} kg/acre</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Income:</span>
                        <span class="detail-value">₹${actualIncome.toLocaleString('en-IN')}</span>
                    </div>
                </div>
                ${record.notes ? `<div class="history-notes">${record.notes}</div>` : ''}
            </div>
        `;
    }).join('');
}

function getFieldName(fieldId) {
    const field = fields.find(f => f.id === fieldId);
    return field ? field.name : 'Unknown';
}

async function saveHistory() {
    try {
        const historyData = {
            field_id: parseInt(document.getElementById('historyFieldId').value),
            crop_name: document.getElementById('historyCropName').value,
            planting_date: document.getElementById('historyPlantingDate').value || null,
            harvest_date: document.getElementById('historyHarvestDate').value || null,
            predicted_yield: parseFloat(document.getElementById('historyPredictedYield').value) || null,
            actual_yield: parseFloat(document.getElementById('historyActualYield').value) || null,
            predicted_income: parseFloat(document.getElementById('historyPredictedIncome').value) || null,
            actual_income: parseFloat(document.getElementById('historyActualIncome').value) || null,
            season: document.getElementById('historySeason').value || null,
            year: parseInt(document.getElementById('historyYear').value) || null,
            notes: document.getElementById('historyNotes').value || null
        };

        if (historyData.planting_date) {
            historyData.planting_date = new Date(historyData.planting_date).toISOString();
        }
        if (historyData.harvest_date) {
            historyData.harvest_date = new Date(historyData.harvest_date).toISOString();
        }

        await api.createCropHistory(historyData);
        showToast('History record saved successfully', 'success');
        closeHistoryModal();
        await loadHistory();
        await loadSummary();
    } catch (error) {
        console.error('Failed to save history:', error);
        showToast('Failed to save history: ' + error.message, 'error');
    }
}

function closeHistoryModal() {
    document.getElementById('historyModal').style.display = 'none';
    document.getElementById('historyForm').reset();
}

function applyFilters() {
    const fieldId = document.getElementById('fieldFilter').value;
    const year = document.getElementById('yearFilter').value;
    loadHistory(fieldId || null, year || null);
}

// Close modal on outside click
window.onclick = function(event) {
    const modal = document.getElementById('historyModal');
    if (event.target == modal) {
        closeHistoryModal();
    }
}

