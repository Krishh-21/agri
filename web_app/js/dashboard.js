// Dashboard Page
document.addEventListener('DOMContentLoaded', async () => {
    await loadDashboard();
});

let yieldChart, expenseChart, incomeExpenseChart;

async function loadDashboard() {
    try {
        // Load stats
        const stats = await api.getDashboardStats();
        displayStats(stats);

        // Load charts
        await loadCharts();

        // Load recent activities
        displayActivities(stats.recent_activities || []);
    } catch (error) {
        console.error('Failed to load dashboard:', error);
        showToast('Failed to load dashboard data', 'error');
    }
}

function displayStats(stats) {
    const statsGrid = document.getElementById('statsGrid');
    statsGrid.innerHTML = `
        <div class="stat-card">
            <div class="stat-icon">🌾</div>
            <div class="stat-content">
                <div class="stat-value">${stats.total_fields || 0}</div>
                <div class="stat-label">Total Fields</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">🏡</div>
            <div class="stat-content">
                <div class="stat-value">${stats.total_farms || 0}</div>
                <div class="stat-label">Total Farms</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">💰</div>
            <div class="stat-content">
                <div class="stat-value">₹${(stats.total_income || 0).toLocaleString('en-IN')}</div>
                <div class="stat-label">Total Income</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">💸</div>
            <div class="stat-content">
                <div class="stat-value">₹${(stats.total_expenses || 0).toLocaleString('en-IN')}</div>
                <div class="stat-label">Total Expenses</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">🌱</div>
            <div class="stat-content">
                <div class="stat-value">${stats.active_crops || 0}</div>
                <div class="stat-label">Active Crops</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">📅</div>
            <div class="stat-content">
                <div class="stat-value">${stats.upcoming_tasks || 0}</div>
                <div class="stat-label">Upcoming Tasks</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">⚠️</div>
            <div class="stat-content">
                <div class="stat-value">${stats.weather_alerts || 0}</div>
                <div class="stat-label">Weather Alerts</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">📈</div>
            <div class="stat-content">
                <div class="stat-value">₹${((stats.total_income || 0) - (stats.total_expenses || 0)).toLocaleString('en-IN')}</div>
                <div class="stat-label">Net Profit</div>
            </div>
        </div>
    `;
}

async function loadCharts() {
    try {
        // Yield Trend Chart
        const yieldData = await api.getYieldTrend(12);
        if (yieldData && yieldData.labels && yieldData.labels.length > 0) {
            const ctx1 = document.getElementById('yieldChart').getContext('2d');
            if (yieldChart) yieldChart.destroy();
            yieldChart = new Chart(ctx1, {
                type: 'line',
                data: {
                    labels: yieldData.labels,
                    datasets: [{
                        label: yieldData.label,
                        data: yieldData.data,
                        borderColor: 'rgb(75, 192, 192)',
                        backgroundColor: 'rgba(75, 192, 192, 0.2)',
                        tension: 0.1
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {
                        legend: { display: true }
                    }
                }
            });
        }

        // Expense Breakdown Chart
        const expenseData = await api.getExpenseBreakdown();
        if (expenseData && expenseData.labels && expenseData.labels.length > 0) {
            const ctx2 = document.getElementById('expenseChart').getContext('2d');
            if (expenseChart) expenseChart.destroy();
            expenseChart = new Chart(ctx2, {
                type: 'doughnut',
                data: {
                    labels: expenseData.labels,
                    datasets: [{
                        label: expenseData.label,
                        data: expenseData.data,
                        backgroundColor: [
                            'rgba(255, 99, 132, 0.8)',
                            'rgba(54, 162, 235, 0.8)',
                            'rgba(255, 206, 86, 0.8)',
                            'rgba(75, 192, 192, 0.8)',
                            'rgba(153, 102, 255, 0.8)',
                        ]
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {
                        legend: { display: true, position: 'bottom' }
                    }
                }
            });
        }

        // Income vs Expense Chart
        const incomeExpenseData = await api.getIncomeVsExpense(6);
        if (incomeExpenseData && incomeExpenseData.labels && incomeExpenseData.labels.length > 0) {
            const ctx3 = document.getElementById('incomeExpenseChart').getContext('2d');
            if (incomeExpenseChart) incomeExpenseChart.destroy();
            incomeExpenseChart = new Chart(ctx3, {
                type: 'bar',
                data: {
                    labels: incomeExpenseData.labels,
                    datasets: [
                        {
                            label: 'Income',
                            data: incomeExpenseData.income,
                            backgroundColor: 'rgba(75, 192, 192, 0.8)',
                        },
                        {
                            label: 'Expenses',
                            data: incomeExpenseData.expenses,
                            backgroundColor: 'rgba(255, 99, 132, 0.8)',
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {
                        legend: { display: true }
                    },
                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            });
        }
    } catch (error) {
        console.error('Failed to load charts:', error);
    }
}

function displayActivities(activities) {
    const activitiesList = document.getElementById('activitiesList');
    if (!activities || activities.length === 0) {
        activitiesList.innerHTML = '<p>No recent activities</p>';
        return;
    }

    activitiesList.innerHTML = activities.map(activity => {
        const date = new Date(activity.date);
        const icon = activity.type === 'crop' ? '🌱' : activity.type === 'expense' ? '💸' : '📝';
        return `
            <div class="activity-item">
                <div class="activity-icon">${icon}</div>
                <div class="activity-content">
                    <div class="activity-title">${activity.title}</div>
                    <div class="activity-date">${date.toLocaleDateString()} ${date.toLocaleTimeString()}</div>
                </div>
            </div>
        `;
    }).join('');
}

