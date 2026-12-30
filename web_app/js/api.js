// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// API Service
class ApiService {
    constructor() {
        this.baseUrl = API_BASE_URL;
    }

    async request(endpoint, options = {}) {
        const url = `${this.baseUrl}${endpoint}`;
        const token = localStorage.getItem('token');
        
        const defaultHeaders = {
            'Content-Type': 'application/json',
        };

        if (token) {
            defaultHeaders['Authorization'] = `Bearer ${token}`;
        }

        const config = {
            ...options,
            headers: {
                ...defaultHeaders,
                ...options.headers,
            },
        };

        try {
            const response = await fetch(url, config);
            
            // Handle empty responses
            const contentType = response.headers.get('content-type');
            let data;
            
            if (contentType && contentType.includes('application/json')) {
                const text = await response.text();
                data = text ? JSON.parse(text) : {};
            } else {
                data = {};
            }

            if (!response.ok) {
                const errorMsg = data.detail || data.message || `HTTP error! status: ${response.status}`;
                throw new Error(errorMsg);
            }

            return data;
        } catch (error) {
            console.error('API Error:', error);
            // If it's a network error, provide helpful message
            if (error.name === 'TypeError' && error.message.includes('fetch')) {
                throw new Error('Cannot connect to server. Please ensure the backend is running on http://localhost:8000');
            }
            throw error;
        }
    }

    // Auth endpoints
    async login(username, password) {
        // OAuth2PasswordRequestForm expects form-urlencoded data
        const params = new URLSearchParams();
        params.append('username', username);
        params.append('password', password);
        
        try {
            const response = await fetch(`${this.baseUrl}/api/v1/auth/login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: params.toString(),
            });

            if (!response.ok) {
                let errorMessage = 'Login failed';
                try {
                    const error = await response.json();
                    errorMessage = error.detail || errorMessage;
                } catch (e) {
                    if (response.status === 0 || response.status === 404) {
                        errorMessage = 'Cannot connect to server. Please ensure the backend is running on port 8000.';
                    } else {
                        errorMessage = `HTTP ${response.status}: ${response.statusText}`;
                    }
                }
                throw new Error(errorMessage);
            }

            const data = await response.json();
            if (data.access_token) {
                localStorage.setItem('token', data.access_token);
                localStorage.setItem('username', username);
            } else {
                throw new Error('No access token received from server');
            }
            return data;
        } catch (error) {
            // Handle network errors
            if (error.name === 'TypeError' || error.message.includes('fetch')) {
                throw new Error('Cannot connect to server. Please ensure the backend is running on http://localhost:8000');
            }
            throw error;
        }
    }

    async register(userData) {
        return this.request('/api/v1/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData),
        });
    }

    async getCurrentUser() {
        return this.request('/api/v1/auth/me');
    }

    // Crop endpoints
    async getCropRecommendation(data) {
        return this.request('/api/v1/crops/recommend', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async listCrops() {
        return this.request('/api/v1/crops/list');
    }

    // Yield prediction
    async predictYield(data) {
        return this.request('/api/v1/yield/predict', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async getAvailableCrops() {
        return this.request('/api/v1/yield/crops');
    }

    // Price forecasting
    async forecastPrice(data) {
        return this.request('/api/v1/price/forecast', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async getPriceTrends(cropName) {
        return this.request(`/api/v1/price/trends/${cropName}`);
    }

    // Field endpoints
    async createField(fieldData) {
        return this.request('/api/v1/fields/', {
            method: 'POST',
            body: JSON.stringify(fieldData),
        });
    }

    async getFields() {
        return this.request('/api/v1/fields/');
    }

    async getField(fieldId) {
        return this.request(`/api/v1/fields/${fieldId}`);
    }

    async getFieldRecommendation(fieldId) {
        return this.request(`/api/v1/fields/${fieldId}/recommend`, {
            method: 'POST',
        });
    }

    // Dashboard endpoints
    async getDashboardStats() {
        return this.request('/api/v1/dashboard/stats');
    }

    async getYieldTrend(months = 12) {
        return this.request(`/api/v1/dashboard/charts/yield-trend?months=${months}`);
    }

    async getExpenseBreakdown() {
        return this.request('/api/v1/dashboard/charts/expense-breakdown');
    }

    async getIncomeVsExpense(months = 6) {
        return this.request(`/api/v1/dashboard/charts/income-vs-expense?months=${months}`);
    }

    // History endpoints
    async createCropHistory(historyData) {
        return this.request('/api/v1/history/', {
            method: 'POST',
            body: JSON.stringify(historyData),
        });
    }

    async getCropHistory(fieldId = null, year = null) {
        let url = '/api/v1/history/';
        const params = new URLSearchParams();
        if (fieldId) params.append('field_id', fieldId);
        if (year) params.append('year', year);
        if (params.toString()) url += '?' + params.toString();
        return this.request(url);
    }

    async getHistorySummary() {
        return this.request('/api/v1/history/stats/summary');
    }

    async updateCropHistory(historyId, historyData) {
        return this.request(`/api/v1/history/${historyId}`, {
            method: 'PUT',
            body: JSON.stringify(historyData),
        });
    }

    async deleteCropHistory(historyId) {
        return this.request(`/api/v1/history/${historyId}`, {
            method: 'DELETE',
        });
    }

    // Expense endpoints
    async createExpense(expenseData) {
        return this.request('/api/v1/expenses/', {
            method: 'POST',
            body: JSON.stringify(expenseData),
        });
    }

    async getExpenses(fieldId = null, category = null, startDate = null, endDate = null) {
        const params = new URLSearchParams();
        if (fieldId) params.append('field_id', fieldId);
        if (category) params.append('category', category);
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);
        const query = params.toString();
        return this.request(`/api/v1/expenses/${query ? '?' + query : ''}`);
    }

    async getExpenseSummary(months = 6) {
        return this.request(`/api/v1/expenses/stats/summary?months=${months}`);
    }

    async updateExpense(expenseId, expenseData) {
        return this.request(`/api/v1/expenses/${expenseId}`, {
            method: 'PUT',
            body: JSON.stringify(expenseData),
        });
    }

    async deleteExpense(expenseId) {
        return this.request(`/api/v1/expenses/${expenseId}`, {
            method: 'DELETE',
        });
    }

    // Weather endpoints
    async getCurrentWeather(location) {
        return this.request(`/api/v1/weather/current?location=${encodeURIComponent(location)}`);
    }

    async getWeatherForecast(location, days = 7) {
        return this.request(`/api/v1/weather/forecast?location=${encodeURIComponent(location)}&days=${days}`);
    }

    async getWeatherAlerts(unreadOnly = false) {
        return this.request(`/api/v1/weather/alerts?unread_only=${unreadOnly}`);
    }

    async markAlertRead(alertId) {
        return this.request(`/api/v1/weather/alerts/${alertId}/read`, {
            method: 'POST',
        });
    }

    async getWeatherHistory(location = null, days = 30) {
        const params = new URLSearchParams();
        if (location) params.append('location', location);
        params.append('days', days);
        return this.request(`/api/v1/weather/history?${params.toString()}`);
    }

    // Calendar endpoints
    async createCalendarTask(taskData) {
        return this.request('/api/v1/calendar/', {
            method: 'POST',
            body: JSON.stringify(taskData),
        });
    }

    async getCalendarTasks(fieldId = null, activityType = null, upcomingOnly = false) {
        const params = new URLSearchParams();
        if (fieldId) params.append('field_id', fieldId);
        if (activityType) params.append('activity_type', activityType);
        if (upcomingOnly) params.append('upcoming_only', 'true');
        const query = params.toString();
        return this.request(`/api/v1/calendar/${query ? '?' + query : ''}`);
    }

    async getUpcomingTasks(days = 7) {
        return this.request(`/api/v1/calendar/upcoming?days=${days}`);
    }

    async completeTask(taskId) {
        return this.request(`/api/v1/calendar/${taskId}/complete`, {
            method: 'POST',
        });
    }

    async updateTask(taskId, taskData) {
        return this.request(`/api/v1/calendar/${taskId}`, {
            method: 'PUT',
            body: JSON.stringify(taskData),
        });
    }

    async deleteTask(taskId) {
        return this.request(`/api/v1/calendar/${taskId}`, {
            method: 'DELETE',
        });
    }

    // Pest & Disease endpoints
    async createPestDisease(data) {
        return this.request('/api/v1/pest-disease/', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async getPestDisease(fieldId = null, type = null, status = null) {
        const params = new URLSearchParams();
        if (fieldId) params.append('field_id', fieldId);
        if (type) params.append('type', type);
        if (status) params.append('status', status);
        const query = params.toString();
        return this.request(`/api/v1/pest-disease/${query ? '?' + query : ''}`);
    }

    async resolvePestDisease(recordId) {
        return this.request(`/api/v1/pest-disease/${recordId}/resolve`, {
            method: 'PUT',
        });
    }

    async getPestDiseaseDatabase(cropName = null) {
        const params = cropName ? `?crop_name=${cropName}` : '';
        return this.request(`/api/v1/pest-disease/database${params}`);
    }

    // Fertilizer endpoints
    async calculateFertilizer(data) {
        return this.request('/api/v1/fertilizer/calculate', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async getFertilizerRecommendations(fieldId) {
        return this.request(`/api/v1/fertilizer/recommendations/${fieldId}`);
    }

    // Irrigation endpoints
    async createIrrigationRecord(data) {
        return this.request('/api/v1/irrigation/', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    async getIrrigationRecords(fieldId = null, startDate = null, endDate = null) {
        const params = new URLSearchParams();
        if (fieldId) params.append('field_id', fieldId);
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);
        const query = params.toString();
        return this.request(`/api/v1/irrigation/${query ? '?' + query : ''}`);
    }

    async calculateIrrigationNeeds(fieldId, cropName) {
        return this.request(`/api/v1/irrigation/calculate/${fieldId}?crop_name=${cropName}`);
    }

    async getIrrigationStats(fieldId, months = 3) {
        return this.request(`/api/v1/irrigation/stats/${fieldId}?months=${months}`);
    }

    // Forum endpoints
    async createForumPost(postData) {
        return this.request('/api/v1/forum/posts', {
            method: 'POST',
            body: JSON.stringify(postData),
        });
    }

    async getForumPosts(category = null, cropName = null, region = null, limit = 20, skip = 0) {
        const params = new URLSearchParams();
        if (category) params.append('category', category);
        if (cropName) params.append('crop_name', cropName);
        if (region) params.append('region', region);
        params.append('limit', limit);
        params.append('skip', skip);
        return this.request(`/api/v1/forum/posts?${params.toString()}`);
    }

    async getForumPost(postId) {
        return this.request(`/api/v1/forum/posts/${postId}`);
    }

    async createForumComment(postId, commentData) {
        return this.request(`/api/v1/forum/posts/${postId}/comments`, {
            method: 'POST',
            body: JSON.stringify(commentData),
        });
    }

    async getForumComments(postId) {
        return this.request(`/api/v1/forum/posts/${postId}/comments`);
    }

    async upvotePost(postId) {
        return this.request(`/api/v1/forum/posts/${postId}/upvote`, {
            method: 'POST',
        });
    }

    // Notifications endpoints
    async getNotifications(unreadOnly = false) {
        return this.request(`/api/v1/notifications/?unread_only=${unreadOnly}`);
    }

    async getUnreadCount() {
        return this.request('/api/v1/notifications/unread-count');
    }

    async markNotificationRead(notificationId) {
        return this.request(`/api/v1/notifications/${notificationId}/read`, {
            method: 'POST',
        });
    }

    async markAllNotificationsRead() {
        return this.request('/api/v1/notifications/mark-all-read', {
            method: 'POST',
        });
    }

    async deleteNotification(notificationId) {
        return this.request(`/api/v1/notifications/${notificationId}`, {
            method: 'DELETE',
        });
    }

    // Knowledge Base endpoints
    async getKnowledgeArticles(category = null, featuredOnly = false, limit = 20, skip = 0) {
        const params = new URLSearchParams();
        if (category) params.append('category', category);
        if (featuredOnly) params.append('featured_only', 'true');
        params.append('limit', limit);
        params.append('skip', skip);
        return this.request(`/api/v1/knowledge/articles?${params.toString()}`);
    }

    async getKnowledgeArticle(articleId) {
        return this.request(`/api/v1/knowledge/articles/${articleId}`);
    }

    async getKnowledgeCategories() {
        return this.request('/api/v1/knowledge/categories');
    }

    async getCropArticle(cropName, lang = 'en', refresh = false) {
        const params = new URLSearchParams();
        params.append('lang', lang);
        if (refresh) params.append('refresh', 'true');
        return this.request(`/api/v1/knowledge/crop/${encodeURIComponent(cropName)}?${params.toString()}`);
    }

    async searchKnowledge(query, lang = 'en', limit = 10) {
        const params = new URLSearchParams();
        params.append('query', query);
        params.append('lang', lang);
        params.append('limit', limit);
        return this.request(`/api/v1/knowledge/search?${params.toString()}`);
    }

    // Export/Import endpoints
    async exportData() {
        return this.request('/api/v1/export/export');
    }

    async importData(data) {
        return this.request('/api/v1/export/import', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    }

    // Field Notes endpoints
    async createFieldNote(noteData) {
        return this.request('/api/v1/fields/notes', {
            method: 'POST',
            body: JSON.stringify(noteData),
        });
    }

    async getFieldNotes(fieldId) {
        return this.request(`/api/v1/fields/notes/${fieldId}`);
    }

    // Field Photos endpoints
    async uploadFieldPhoto(fieldId, file, caption = null) {
        const formData = new FormData();
        formData.append('file', file);
        if (caption) formData.append('caption', caption);
        
        const token = localStorage.getItem('token');
        const response = await fetch(`${this.baseUrl}/api/v1/fields/photos/${fieldId}`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
            },
            body: formData,
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Upload failed');
        }
        
        return response.json();
    }

    async getFieldPhotos(fieldId) {
        return this.request(`/api/v1/fields/photos/${fieldId}`);
    }

    // Analytics endpoints
    async getSiteVisits() {
        return this.request('/api/v1/analytics/site-visits');
    }

    async trackVisit() {
        return this.request('/api/v1/analytics/track-visit', {
            method: 'POST',
        });
    }
}

// Create global instance
const api = new ApiService();

