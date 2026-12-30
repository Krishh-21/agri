// Export/Import Page
let selectedFile = null;

async function exportData() {
    const statusDiv = document.getElementById('exportStatus');
    statusDiv.innerHTML = '<p>Exporting data...</p>';
    statusDiv.style.display = 'block';
    
    try {
        const data = await api.exportData();
        
        // Create download
        const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `agri_export_${new Date().toISOString().split('T')[0]}.json`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
        
        statusDiv.innerHTML = '<p style="color: var(--success-color);">✅ Data exported successfully!</p>';
        
        // Show preview
        document.getElementById('dataPreview').style.display = 'block';
        document.getElementById('previewContent').textContent = JSON.stringify(data, null, 2);
    } catch (error) {
        console.error('Export failed:', error);
        statusDiv.innerHTML = '<p style="color: var(--error-color);">❌ Export failed: ' + error.message + '</p>';
    }
}

function handleFileSelect(event) {
    const file = event.target.files[0];
    if (file) {
        selectedFile = file;
        document.getElementById('importBtn').disabled = false;
        document.getElementById('importStatus').innerHTML = `<p>Selected: ${file.name}</p>`;
        document.getElementById('importStatus').style.display = 'block';
    }
}

async function importData() {
    if (!selectedFile) {
        showToast('Please select a file first', 'warning');
        return;
    }
    
    const statusDiv = document.getElementById('importStatus');
    statusDiv.innerHTML = '<p>Importing data...</p>';
    
    try {
        const text = await selectedFile.text();
        const data = JSON.parse(text);
        
        const result = await api.importData(data);
        statusDiv.innerHTML = `<p style="color: var(--success-color);">✅ ${result.message}</p>`;
        showToast('Data imported successfully!', 'success');
        
        // Reset
        selectedFile = null;
        document.getElementById('importFile').value = '';
        document.getElementById('importBtn').disabled = true;
    } catch (error) {
        console.error('Import failed:', error);
        statusDiv.innerHTML = '<p style="color: var(--error-color);">❌ Import failed: ' + error.message + '</p>';
        showToast('Import failed: ' + error.message, 'error');
    }
}

