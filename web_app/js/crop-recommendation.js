// Crop Recommendation Page
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('recommendationForm');
    const resultsCard = document.getElementById('resultsCard');
    const resultsContent = document.getElementById('resultsContent');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const submitBtn = document.getElementById('submitBtn');

    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            // Show loading
            loadingIndicator.style.display = 'block';
            resultsCard.style.display = 'none';
            submitBtn.disabled = true;

            const formData = {
                nitrogen: parseFloat(document.getElementById('nitrogen').value),
                phosphorus: parseFloat(document.getElementById('phosphorus').value),
                potassium: parseFloat(document.getElementById('potassium').value),
                temperature: parseFloat(document.getElementById('temperature').value),
                humidity: parseFloat(document.getElementById('humidity').value),
                ph: parseFloat(document.getElementById('ph').value),
                rainfall: parseFloat(document.getElementById('rainfall').value),
            };

            try {
                const result = await api.getCropRecommendation(formData);
                displayResults(result);
            } catch (error) {
                showError(error.message || 'Failed to get recommendation');
            } finally {
                loadingIndicator.style.display = 'none';
                submitBtn.disabled = false;
            }
        });
    }

    function displayResults(result) {
        resultsContent.innerHTML = `
            <div class="result-card">
                <div class="result-item">
                    <span class="result-label">Recommended Crop:</span>
                    <span class="result-value">${result.crop_name}${result.crop_name_hindi ? ' (' + result.crop_name_hindi + ')' : ''}</span>
                </div>
                ${result.msp_2024 ? `
                <div class="result-item">
                    <span class="result-label">MSP 2024 (per quintal):</span>
                    <span class="result-value">₹${result.msp_2024.toLocaleString('en-IN')}</span>
                </div>
                ` : ''}
                <div class="result-item">
                    <span class="result-label">Confidence Score:</span>
                    <span class="result-value">${(result.confidence_score * 100).toFixed(1)}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Yield:</span>
                    <span class="result-value">${result.expected_yield} kg/acre</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Income:</span>
                    <span class="result-value">₹${result.expected_income.toLocaleString('en-IN')}/acre</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Recommended Season:</span>
                    <span class="result-value">${result.recommended_season}</span>
                </div>
            </div>
            ${result.fertilizer_suggestion ? `
                <div class="result-card">
                    <h3>Fertilizer Suggestions</h3>
                    <ul style="margin-top: 1rem; padding-left: 1.5rem;">
                        ${result.fertilizer_suggestion.suggestions.map(s => `<li>${s}</li>`).join('')}
                    </ul>
                </div>
            ` : ''}
        `;
        resultsCard.style.display = 'block';
        resultsCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function showError(message) {
        resultsContent.innerHTML = `
            <div class="error-message" style="padding: 1rem; background: #ffebee; border-radius: 8px;">
                <strong>Error:</strong> ${message}
            </div>
        `;
        resultsCard.style.display = 'block';
    }
});

