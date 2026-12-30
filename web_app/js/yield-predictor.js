// Yield Predictor Page
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('yieldForm');
    const resultsCard = document.getElementById('resultsCard');
    const resultsContent = document.getElementById('resultsContent');

    // Form submission
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            const submitBtn = form.querySelector('button[type="submit"]');
            const originalText = submitBtn.textContent;
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner" style="width: 20px; height: 20px; border-width: 2px; display: inline-block; margin-right: 8px;"></span> Predicting...';

            try {
                const data = {
                    crop_name: document.getElementById('cropName').value,
                    area: parseFloat(document.getElementById('area').value),
                    nitrogen: parseFloat(document.getElementById('nitrogen').value),
                    phosphorus: parseFloat(document.getElementById('phosphorus').value),
                    potassium: parseFloat(document.getElementById('potassium').value),
                    temperature: parseFloat(document.getElementById('temperature').value),
                    humidity: parseFloat(document.getElementById('humidity').value),
                    ph: parseFloat(document.getElementById('ph').value),
                    rainfall: parseFloat(document.getElementById('rainfall').value),
                    irrigation_available: document.getElementById('irrigationAvailable').checked
                };

                // Add optional fields if provided
                const organicCarbon = document.getElementById('organicCarbon').value;
                if (organicCarbon) {
                    data.organic_carbon = parseFloat(organicCarbon);
                }

                const electricalConductivity = document.getElementById('electricalConductivity').value;
                if (electricalConductivity) {
                    data.electrical_conductivity = parseFloat(electricalConductivity);
                }

                const result = await api.predictYield(data);
                displayResults(result);
                
                if (typeof showToast === 'function') {
                    showToast('Yield prediction completed!', 'success');
                }
            } catch (error) {
                showError(error.message || 'Failed to predict yield');
                if (typeof showToast === 'function') {
                    showToast('Failed to predict yield', 'error');
                }
            } finally {
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
            }
        });
    }

    function displayResults(result) {
        const yieldCategoryColors = {
            'Excellent': 'var(--success-color)',
            'High': '#4caf50',
            'Medium': 'var(--warning-color)',
            'Low': 'var(--error-color)'
        };

        const categoryColor = yieldCategoryColors[result.yield_category] || 'var(--text-color)';

        resultsContent.innerHTML = `
            <div class="result-card">
                <h3>Yield Prediction Summary</h3>
                <div class="result-item">
                    <span class="result-label">Crop:</span>
                    <span class="result-value">${result.crop_name.charAt(0).toUpperCase() + result.crop_name.slice(1)}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Field Area:</span>
                    <span class="result-value">${result.area} acres</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Predicted Yield (per acre):</span>
                    <span class="result-value" style="font-size: 1.2rem; font-weight: 700;">${result.predicted_yield_per_acre.toLocaleString('en-IN')} kg/acre</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Total Predicted Yield:</span>
                    <span class="result-value" style="font-size: 1.3rem; font-weight: 700; color: var(--primary-color);">${result.total_yield.toLocaleString('en-IN')} kg</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Yield Category:</span>
                    <span class="result-value" style="color: ${categoryColor}; font-weight: 700; font-size: 1.1rem;">${result.yield_category}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Income:</span>
                    <span class="result-value" style="color: var(--success-color); font-size: 1.2rem;">₹${result.expected_income.toLocaleString('en-IN')}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Confidence:</span>
                    <span class="result-value">${(result.confidence * 100).toFixed(1)}%</span>
                </div>
            </div>

            <div class="result-card">
                <h3>Yield Factors</h3>
                <div class="result-item">
                    <span class="result-label">Soil Fertility:</span>
                    <span class="result-value">${(result.yield_factors.soil_fertility * 100).toFixed(1)}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Climate Conditions:</span>
                    <span class="result-value">${(result.yield_factors.climate * 100).toFixed(1)}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Water Availability:</span>
                    <span class="result-value">${(result.yield_factors.water * 100).toFixed(1)}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Overall Factor:</span>
                    <span class="result-value" style="font-weight: 700;">${(result.yield_factors.overall * 100).toFixed(1)}%</span>
                </div>
            </div>

            <div class="result-card">
                <h3>Recommendations for Improvement</h3>
                <ul style="margin-top: 1rem; padding-left: 1.5rem; line-height: 1.8;">
                    ${result.recommendations.map(rec => `<li style="margin-bottom: 0.5rem;">${rec}</li>`).join('')}
                </ul>
            </div>

            <div class="result-card" style="background: var(--bg-color);">
                <h3>Base Information</h3>
                <div class="result-item">
                    <span class="result-label">Base Yield (per acre):</span>
                    <span class="result-value">${result.base_yield.toLocaleString('en-IN')} kg/acre</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Yield Improvement:</span>
                    <span class="result-value" style="color: ${result.predicted_yield_per_acre > result.base_yield ? 'var(--success-color)' : 'var(--text-color)'};">
                        ${((result.predicted_yield_per_acre / result.base_yield - 1) * 100).toFixed(1)}%
                    </span>
                </div>
            </div>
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



