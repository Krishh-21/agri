import React, { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Form, Button, Spinner, Alert, Row, Col } from 'react-bootstrap';
import { predictYield } from '../services/api';
import FeatureImportanceChart from '../components/FeatureImportanceChart';

const YieldPrediction = () => {
    const { t } = useTranslation();
    const [formData, setFormData] = useState({
        crop: '',
        soil_type: 'Loam',
        nitrogen: 0,
        phosphorus: 0,
        potassium: 0,
        temperature: 25,
        rainfall: 100,
        humidity: 60,
        ph: 6.5,
        season: 'Kharif',
        area: 1
    });

    const [prediction, setPrediction] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: name === 'area' || name === 'temperature' || name === 'rainfall' ||
                name === 'humidity' || name === 'ph' ? parseFloat(value) : value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);

        try {
            const result = await predictYield(formData);
            setPrediction(result);
        } catch (err) {
            setError(t('yieldPrediction.apiError'));
            console.error('Yield prediction error:', err);
        } finally {
            setLoading(false);
        }
    };

    // Crop options from backend model training data
    const cropOptions = [
        'Rice', 'Maize', 'Chickpea', 'Kidneybeans', 'Pigeonpeas',
        'Mothbeans', 'Mungbean', 'Blackgram', 'Lentil', 'Pomegranate',
        'Banana', 'Mango', 'Grapes', 'Watermelon', 'Muskmelon',
        'Apple', 'Orange', 'Papaya', 'Coconut', 'Cotton', 'Jute', 'Coffee'
    ];

    const seasonOptions = ['Kharif', 'Rabi', 'Zaid', 'Whole Year'];
    const soilOptions = ['Sandy', 'Loamy', 'Black', 'Red', 'Clayey'];

    return (
        <div className="container mt-4">
            <h2>{t('yieldPrediction.title')}</h2>
            <p className="text-muted">{t('yieldPrediction.description')}</p>

            {error && <Alert variant="danger">{error}</Alert>}

            <Form onSubmit={handleSubmit}>
                <Row>
                    <Col md={6}>
                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.crop')}</Form.Label>
                            <Form.Control
                                as="select"
                                name="crop"
                                value={formData.crop}
                                onChange={handleChange}
                                required
                            >
                                <option value="">{t('common.selectOption')}</option>
                                {cropOptions.map(crop => (
                                    <option key={crop} value={crop}>{crop}</option>
                                ))}
                            </Form.Control>
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.soilType')}</Form.Label>
                            <Form.Control
                                as="select"
                                name="soil_type"
                                value={formData.soil_type}
                                onChange={handleChange}
                                required
                            >
                                {soilOptions.map(soil => (
                                    <option key={soil} value={soil}>{soil}</option>
                                ))}
                            </Form.Control>
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.nitrogen')} (kg/ha)</Form.Label>
                            <Form.Control
                                type="number"
                                name="nitrogen"
                                value={formData.nitrogen}
                                onChange={handleChange}
                                min="0"
                                step="1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.phosphorus')} (kg/ha)</Form.Label>
                            <Form.Control
                                type="number"
                                name="phosphorus"
                                value={formData.phosphorus}
                                onChange={handleChange}
                                min="0"
                                step="1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.potassium')} (kg/ha)</Form.Label>
                            <Form.Control
                                type="number"
                                name="potassium"
                                value={formData.potassium}
                                onChange={handleChange}
                                min="0"
                                step="1"
                                required
                            />
                        </Form.Group>
                    </Col>

                    <Col md={6}>
                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.temperature')} (°C)</Form.Label>
                            <Form.Control
                                type="number"
                                name="temperature"
                                value={formData.temperature}
                                onChange={handleChange}
                                min="-10"
                                max="50"
                                step="0.1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.rainfall')} (mm)</Form.Label>
                            <Form.Control
                                type="number"
                                name="rainfall"
                                value={formData.rainfall}
                                onChange={handleChange}
                                min="0"
                                step="1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.humidity')} (%)</Form.Label>
                            <Form.Control
                                type="number"
                                name="humidity"
                                value={formData.humidity}
                                onChange={handleChange}
                                min="0"
                                max="100"
                                step="1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.ph')}</Form.Label>
                            <Form.Control
                                type="number"
                                name="ph"
                                value={formData.ph}
                                onChange={handleChange}
                                min="0"
                                max="14"
                                step="0.1"
                                required
                            />
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.season')}</Form.Label>
                            <Form.Control
                                as="select"
                                name="season"
                                value={formData.season}
                                onChange={handleChange}
                                required
                            >
                                {seasonOptions.map(season => (
                                    <option key={season} value={season}>{season}</option>
                                ))}
                            </Form.Control>
                        </Form.Group>

                        <Form.Group className="mb-3">
                            <Form.Label>{t('yieldPrediction.area')} (hectares)</Form.Label>
                            <Form.Control
                                type="number"
                                name="area"
                                value={formData.area}
                                onChange={handleChange}
                                min="0.1"
                                step="0.1"
                                required
                            />
                        </Form.Group>
                    </Col>
                </Row>

                <Button
                    variant="primary"
                    type="submit"
                    disabled={loading}
                >
                    {loading ? (
                        <>
                            <Spinner animation="border" size="sm" /> {t('common.calculating')}
                        </>
                    ) : t('common.predict')}
                </Button>
            </Form>

            {prediction && (
                <div className="mt-4">
                    <h3>{t('yieldPrediction.resultsTitle')}</h3>
                    <Alert variant="success">
                        <h4>{t('yieldPrediction.predictedYield')}:
                            <strong>{prediction.predicted_yield.toFixed(2)} kg/ha</strong>
                        </h4>
                        <p>
                            {t('yieldPrediction.confidenceInterval')}:
                            {prediction.prediction_interval[0].toFixed(2)} -
                            {prediction.prediction_interval[1].toFixed(2)} kg/ha
                        </p>
                        <p>
                            {t('yieldPrediction.totalProduction')}:
                            <strong>{(prediction.predicted_yield * formData.area).toFixed(2)} kg</strong>
                        </p>
                    </Alert>

                    <h4>{t('yieldPrediction.featureImportance')}</h4>
                    <FeatureImportanceChart data={prediction.feature_importance} />

                    <div className="mt-3">
                        <h5>{t('yieldPrediction.recommendations')}</h5>
                        <ul>
                            {prediction.recommendations.map((rec, idx) => (
                                <li key={idx}>{rec}</li>
                            ))}
                        </ul>
                    </div>
                </div>
            )}
        </div>
    );
};

export default YieldPrediction;