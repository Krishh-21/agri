// Income Optimizer Page
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('optimizerForm');
    const cropOptions = document.getElementById('cropOptions');
    const addCropBtn = document.getElementById('addCropBtn');
    const resultsCard = document.getElementById('resultsCard');
    const resultsContent = document.getElementById('resultsContent');

    // Add crop option
    if (addCropBtn) {
        addCropBtn.addEventListener('click', () => {
            const cropOption = document.createElement('div');
            cropOption.className = 'crop-option';
            cropOption.innerHTML = `
                <input type="text" placeholder="Crop name" class="crop-name" required>
                <input type="number" placeholder="Area (acres)" class="crop-area" step="0.1" required>
                <input type="number" placeholder="Expected Income (₹)" class="crop-income" step="0.01" required>
                <input type="number" placeholder="Cost/acre (₹)" class="crop-cost" step="0.01" required>
                <button type="button" class="btn-remove">×</button>
            `;
            cropOptions.appendChild(cropOption);
            
            // Add remove functionality
            cropOption.querySelector('.btn-remove').addEventListener('click', () => {
                cropOption.remove();
            });
        });
    }

    // Remove crop option
    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('btn-remove')) {
            e.target.closest('.crop-option').remove();
        }
    });

    // Form submission
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            const availableArea = parseFloat(document.getElementById('availableArea').value);
            const budget = parseFloat(document.getElementById('budget').value);
            
            const crops = Array.from(cropOptions.children).map(option => {
                const name = option.querySelector('.crop-name').value;
                const area = parseFloat(option.querySelector('.crop-area').value);
                const income = parseFloat(option.querySelector('.crop-income').value);
                const cost = parseFloat(option.querySelector('.crop-cost').value);
                
                return {
                    crop_name: name,
                    area: area,
                    expected_income: income,
                    cost_per_acre: cost,
                    confidence_score: 0.8
                };
            });

            try {
                const result = await api.optimizeIncome({
                    available_area: availableArea,
                    budget: budget,
                    crops: crops
                });
                displayResults(result);
            } catch (error) {
                showError(error.message || 'Failed to optimize income');
            }
        });
    }

    function displayResults(result) {
        resultsContent.innerHTML = `
            <div class="result-card">
                <h3>Optimization Summary</h3>
                <div class="result-item">
                    <span class="result-label">Total Area Allocated:</span>
                    <span class="result-value">${result.total_area_allocated} acres</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Remaining Area:</span>
                    <span class="result-value">${result.remaining_area} acres</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Total Cost:</span>
                    <span class="result-value">₹${result.total_cost.toLocaleString('en-IN')}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Income:</span>
                    <span class="result-value">₹${result.total_expected_income.toLocaleString('en-IN')}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Profit:</span>
                    <span class="result-value" style="color: var(--success-color); font-size: 1.2rem;">₹${result.expected_profit.toLocaleString('en-IN')}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Budget Utilization:</span>
                    <span class="result-value">${result.budget_utilization}%</span>
                </div>
            </div>
            <div class="result-card">
                <h3>Recommended Crop Allocation</h3>
                ${result.recommendations.map(rec => `
                    <div class="result-item">
                        <div>
                            <strong>${rec.crop_name}</strong><br>
                            <small>Area: ${rec.recommended_area} acres | Income: ₹${rec.expected_income.toLocaleString('en-IN')} | Cost: ₹${rec.cost.toLocaleString('en-IN')}</small>
                        </div>
                        <span class="result-value">Profit: ₹${rec.profit.toLocaleString('en-IN')}</span>
                    </div>
                `).join('')}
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

