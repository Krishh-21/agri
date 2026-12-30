import React, { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { TextField, Button, CircularProgress, Typography, Paper, Grid, Box } from '@mui/material';
import { recommendCrop } from '../services/api';

const CropRecommendation = () => {
    const { t } = useTranslation();
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState('');
    const [formData, setFormData] = useState({
        nitrogen: 0,
        phosphorus: 0,
        potassium: 0,
        temperature: 0,
        humidity: 0,
        ph: 0,
        rainfall: 0
    });

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: parseFloat(value) || 0
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        setResult(null);

        try {
            const response = await recommendCrop(formData);
            setResult(response);
        } catch (err) {
            console.error('Crop recommendation error:', err);
            setError(t('cropRecommendation.apiError'));
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="container mt-4">
            <h2>{t('cropRecommendation.title')}</h2>
            <p className="text-muted">{t('cropRecommendation.description')}</p>

            {error && <div className="alert alert-danger">{error}</div>}

            <Paper elevation={3} className="p-4 mb-4">
                <form onSubmit={handleSubmit}>
                    <Grid container spacing={3}>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.nitrogen')}
                                name="nitrogen"
                                type="number"
                                value={formData.nitrogen}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.phosphorus')}
                                name="phosphorus"
                                type="number"
                                value={formData.phosphorus}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.potassium')}
                                name="potassium"
                                type="number"
                                value={formData.potassium}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.temperature')}
                                name="temperature"
                                type="number"
                                value={formData.temperature}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.humidity')}
                                name="humidity"
                                type="number"
                                value={formData.humidity}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.ph')}
                                name="ph"
                                type="number"
                                value={formData.ph}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12} sm={6} md={4}>
                            <TextField
                                fullWidth
                                label={t('cropRecommendation.rainfall')}
                                name="rainfall"
                                type="number"
                                value={formData.rainfall}
                                onChange={handleChange}
                                variant="outlined"
                            />
                        </Grid>
                        <Grid item xs={12}>
                            <Button
                                variant="contained"
                                color="primary"
                                type="submit"
                                disabled={loading}
                            >
                                {loading ? <CircularProgress size={24} /> : t('common.recommend')}
                            </Button>
                        </Grid>
                    </Grid>
                </form>
            </Paper>

            {result && (
                <Paper elevation={3} className="p-4">
                    <Typography variant="h5" gutterBottom>
                        {t('cropRecommendation.resultTitle')}
                    </Typography>
                    <Typography variant="h6" color="primary">
                        {t('cropRecommendation.recommendedCrop')}: <strong>{result.recommended_crop}</strong>
                    </Typography>
                    <Typography variant="body1">
                        {t('cropRecommendation.confidence')}: {result.confidence.toFixed(2)}%
                    </Typography>

                    {result.alternatives && result.alternatives.length > 0 && (
                        <Box mt={3}>
                            <Typography variant="h6">{t('cropRecommendation.alternatives')}:</Typography>
                            <ul>
                                {result.alternatives.map((alt, index) => (
                                    <li key={index}>
                                        {alt.crop}: {alt.confidence.toFixed(2)}%
                                    </li>
                                ))}
                            </ul>
                        </Box>
                    )}
                </Paper>
            )}
        </div>
    );
};

export default CropRecommendation;