// Weather Page
document.addEventListener('DOMContentLoaded', async () => {
    await loadCurrentWeather();
    await loadWeatherAlerts();
});

async function loadCurrentWeather() {
    const location = document.getElementById('locationInput').value || 'Mumbai';
    try {
        const weather = await api.getCurrentWeather(location);
        displayCurrentWeather(weather, location);
        
        // Load forecast
        const forecast = await api.getWeatherForecast(location, 7);
        displayForecast(forecast.forecast || []);
    } catch (error) {
        console.error('Failed to load weather:', error);
        showToast('Failed to load weather data', 'error');
    }
}

function displayCurrentWeather(weather, location) {
    const currentWeatherDiv = document.getElementById('currentWeather');
    currentWeatherDiv.innerHTML = `
        <div class="weather-current">
            <div class="weather-location">
                <h2>${location}</h2>
                <p class="weather-description">${weather.description || 'Clear sky'}</p>
            </div>
            <div class="weather-main">
                <div class="weather-temp">${weather.temperature || 'N/A'}°C</div>
                <div class="weather-icon">${getWeatherIcon(weather.weather_condition)}</div>
            </div>
            <div class="weather-details">
                <div class="weather-detail-item">
                    <span class="detail-label">Humidity:</span>
                    <span class="detail-value">${weather.humidity || 'N/A'}%</span>
                </div>
                <div class="weather-detail-item">
                    <span class="detail-label">Rainfall:</span>
                    <span class="detail-value">${weather.rainfall || 0} mm</span>
                </div>
                <div class="weather-detail-item">
                    <span class="detail-label">Wind Speed:</span>
                    <span class="detail-value">${weather.wind_speed || 'N/A'} km/h</span>
                </div>
            </div>
        </div>
    `;
}

function displayForecast(forecast) {
    const forecastDiv = document.getElementById('weatherForecast');
    if (!forecast || forecast.length === 0) {
        forecastDiv.innerHTML = '<p>No forecast data available</p>';
        return;
    }

    forecastDiv.innerHTML = forecast.map(day => {
        const date = new Date(day.date);
        return `
            <div class="forecast-card">
                <div class="forecast-date">${date.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'short' })}</div>
                <div class="forecast-icon">${getWeatherIcon(day.condition)}</div>
                <div class="forecast-temp">${day.temperature}°C</div>
                <div class="forecast-details">
                    <div>💧 ${day.rainfall || 0}mm</div>
                    <div>💨 ${day.humidity || 0}%</div>
                </div>
            </div>
        `;
    }).join('');
}

async function loadWeatherAlerts() {
    try {
        const alerts = await api.getWeatherAlerts(true);
        displayAlerts(alerts);
    } catch (error) {
        console.error('Failed to load alerts:', error);
    }
}

function displayAlerts(alerts) {
    const alertsDiv = document.getElementById('weatherAlerts');
    if (!alerts || alerts.length === 0) {
        alertsDiv.innerHTML = '<p>No weather alerts at this time.</p>';
        return;
    }

    alertsDiv.innerHTML = alerts.map(alert => {
        const alertDate = new Date(alert.alert_date);
        const severityColors = {
            low: 'var(--info-color)',
            medium: 'var(--warning-color)',
            high: 'var(--error-color)',
            critical: 'var(--error-color)'
        };
        
        return `
            <div class="alert-card" style="border-left: 4px solid ${severityColors[alert.severity] || 'var(--info-color)'}">
                <div class="alert-header">
                    <h3>${alert.alert_type.charAt(0).toUpperCase() + alert.alert_type.slice(1)} Alert</h3>
                    <span class="alert-severity" style="background: ${severityColors[alert.severity]}">
                        ${alert.severity.toUpperCase()}
                    </span>
                </div>
                <p class="alert-message">${alert.message}</p>
                <div class="alert-date">${alertDate.toLocaleString()}</div>
                <button class="btn btn-small" onclick="markAlertRead(${alert.id})">Mark as Read</button>
            </div>
        `;
    }).join('');
}

async function markAlertRead(alertId) {
    try {
        await api.markAlertRead(alertId);
        showToast('Alert marked as read', 'success');
        await loadWeatherAlerts();
    } catch (error) {
        console.error('Failed to mark alert as read:', error);
    }
}

function getWeatherIcon(condition) {
    const icons = {
        sunny: '☀️',
        clear: '☀️',
        cloudy: '☁️',
        rainy: '🌧️',
        rain: '🌧️',
        storm: '⛈️',
        fog: '🌫️',
        snow: '❄️'
    };
    return icons[condition?.toLowerCase()] || '🌤️';
}

