// Price Forecast Page
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('forecastForm');
    const resultsCard = document.getElementById('resultsCard');
    const resultsContent = document.getElementById('resultsContent');

    // Form submission
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            const submitBtn = form.querySelector('button[type="submit"]');
            const originalText = submitBtn.textContent;
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner" style="width: 20px; height: 20px; border-width: 2px; display: inline-block; margin-right: 8px;"></span> Forecasting...';

            try {
                const data = {
                    crop_name: document.getElementById('cropName').value,
                    forecast_months: parseInt(document.getElementById('forecastMonths').value)
                };

                // Add optional season
                const currentSeason = document.getElementById('currentSeason').value;
                if (currentSeason) {
                    data.current_season = currentSeason;
                }

                const result = await api.forecastPrice(data);
                displayResults(result);
                
                if (typeof showToast === 'function') {
                    showToast('Price forecast completed!', 'success');
                }
            } catch (error) {
                showError(error.message || 'Failed to forecast prices');
                if (typeof showToast === 'function') {
                    showToast('Failed to forecast prices', 'error');
                }
            } finally {
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
            }
        });
    }

    function displayResults(result) {
        const trendColors = {
            'increasing': 'var(--success-color)',
            'decreasing': 'var(--error-color)',
            'stable': 'var(--info-color)'
        };

        const trendColor = trendColors[result.market_analysis.trend_direction] || 'var(--text-color)';

        resultsContent.innerHTML = `
            <div class="result-card">
                <h3>Price Forecast Summary</h3>
                <div class="result-item">
                    <span class="result-label">Crop:</span>
                    <span class="result-value">${result.crop_name.charAt(0).toUpperCase() + result.crop_name.slice(1)} (${result.crop_name_hindi})</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Forecast Period:</span>
                    <span class="result-value">${result.forecast_period_months} months</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Current Market Price:</span>
                    <span class="result-value">₹${result.current_market_price}/kg</span>
                </div>
                ${result.msp_2024 ? `
                <div class="result-item">
                    <span class="result-label">MSP 2024 (Government):</span>
                    <span class="result-value">₹${result.msp_per_kg || (result.msp_2024 / 100).toFixed(2)}/kg</span>
                </div>
                ` : ''}
                <div class="result-item">
                    <span class="result-label">Data Source:</span>
                    <span class="result-value" style="font-size: 0.9rem; color: var(--text-light);">${result.data_source}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Average Forecasted Price:</span>
                    <span class="result-value" style="font-size: 1.2rem; font-weight: 700; color: var(--primary-color);">₹${result.statistics.average_price}/kg</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Price Range:</span>
                    <span class="result-value">₹${result.statistics.minimum_price} - ₹${result.statistics.maximum_price}/kg</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Change:</span>
                    <span class="result-value" style="color: ${result.statistics.price_change_percent >= 0 ? 'var(--success-color)' : 'var(--error-color)'};">
                        ${result.statistics.price_change_percent >= 0 ? '+' : ''}${result.statistics.price_change_percent}%
                    </span>
                </div>
                <div class="result-item">
                    <span class="result-label">Volatility:</span>
                    <span class="result-value">${result.statistics.volatility}%</span>
                </div>
            </div>

            <div class="result-card">
                <h3>Market Analysis</h3>
                <div class="result-item">
                    <span class="result-label">Trend Direction:</span>
                    <span class="result-value" style="color: ${trendColor}; font-weight: 700;">
                        ${result.market_analysis.trend_direction.charAt(0).toUpperCase() + result.market_analysis.trend_direction.slice(1)} 
                        (${result.market_analysis.trend_strength})
                    </span>
                </div>
                <div class="result-item">
                    <span class="result-label">Best Selling Month:</span>
                    <span class="result-value" style="color: var(--success-color); font-weight: 600;">
                        ${result.market_analysis.best_selling_month} (₹${result.market_analysis.best_selling_price}/kg)
                    </span>
                </div>
                <div class="result-item">
                    <span class="result-label">Worst Selling Month:</span>
                    <span class="result-value" style="color: var(--text-light);">
                        ${result.market_analysis.worst_selling_month} (₹${result.market_analysis.worst_selling_price}/kg)
                    </span>
                </div>
                <div class="result-item">
                    <span class="result-label">Market Outlook:</span>
                    <span class="result-value" style="font-style: italic;">${result.market_analysis.market_outlook}</span>
                </div>
            </div>

            <div class="result-card">
                <h3>Monthly Price Forecast</h3>
                <div style="overflow-x: auto;">
                    <table style="width: 100%; border-collapse: collapse; margin-top: 1rem;">
                        <thead>
                            <tr style="background: var(--bg-color); border-bottom: 2px solid var(--border-color);">
                                <th style="padding: 1rem; text-align: left;">Month</th>
                                <th style="padding: 1rem; text-align: left;">Season</th>
                                <th style="padding: 1rem; text-align: right;">Price (₹/kg)</th>
                                <th style="padding: 1rem; text-align: right;">Confidence</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${result.forecasts.map((forecast, index) => `
                                <tr style="border-bottom: 1px solid var(--border-color); ${index === 0 ? 'background: rgba(46, 125, 50, 0.05);' : ''}">
                                    <td style="padding: 0.75rem;">${forecast.month}</td>
                                    <td style="padding: 0.75rem;">${forecast.season}</td>
                                    <td style="padding: 0.75rem; text-align: right; font-weight: 600; color: var(--primary-color);">₹${forecast.predicted_price}</td>
                                    <td style="padding: 0.75rem; text-align: right;">${(forecast.confidence * 100).toFixed(0)}%</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            </div>

            <div class="result-card">
                <h3>Recommendations</h3>
                <ul style="margin-top: 1rem; padding-left: 1.5rem; line-height: 1.8;">
                    ${result.recommendations.map(rec => `<li style="margin-bottom: 0.5rem;">${rec}</li>`).join('')}
                </ul>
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

