import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Helper functions
const handleResponse = (response) => {
    if (response.status >= 200 && response.status < 300) {
        return response.data;
    }
    throw new Error(response.statusText);
};

const handleError = (error) => {
    if (error.response) {
        throw new Error(error.response.data.detail || 'API request failed');
    } else if (error.request) {
        throw new Error('No response received from server');
    } else {
        throw new Error('Error setting up request');
    }
};

// API functions
export const recommendCrop = async (data) => {
    try {
        const response = await api.post('/api/crop/recommend', data);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const predictYield = async (data) => {
    try {
        const response = await api.post('/api/yield/predict', data);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const forecastPrice = async (data) => {
    try {
        const response = await api.post('/api/price/forecast', data);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const assessRisk = async (data) => {
    try {
        const response = await api.post('/api/risk/assess', data);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const optimizePortfolio = async (data) => {
    try {
        const response = await api.post('/api/portfolio/optimize', data);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const batchPredict = async (requests) => {
    try {
        const response = await api.post('/api/batch/predict', requests);
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export const getApiHealth = async () => {
    try {
        const response = await api.get('/api/health');
        return handleResponse(response);
    } catch (error) {
        handleError(error);
    }
};

export default {
    recommendCrop,
    predictYield,
    forecastPrice,
    assessRisk,
    optimizePortfolio,
    batchPredict,
    getApiHealth
};