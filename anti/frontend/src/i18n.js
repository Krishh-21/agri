import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

// Translation resources
const resources = {
    en: {
        translation: {
            // Navigation
            'nav.dashboard': 'Dashboard',
            'nav.crop_recommendation': 'Crop Recommendation',
            'nav.yield_prediction': 'Yield Prediction',
            'nav.price_forecasting': 'Price Forecasting',
            'nav.risk_assessment': 'Risk Assessment',
            'nav.portfolio_optimization': 'Portfolio Optimization',
            'nav.settings': 'Settings',
            'nav.language': 'Language',

            // Common
            'common.submit': 'Submit',
            'common.reset': 'Reset',
            'common.loading': 'Loading...',
            'common.error': 'Error',
            'common.success': 'Success',
            'common.predict': 'Predict',
            'common.analyze': 'Analyze',
            'common.optimize': 'Optimize',
            'common.results': 'Results',

            // Dashboard
            'dashboard.title': 'Agricultural Income AI Dashboard',
            'dashboard.welcome': 'Welcome to AI-Driven Agricultural Decision Support System',
            'dashboard.description': 'This system helps farmers and agricultural planners make data-driven decisions using AI models.',
            'dashboard.features': 'Features',
            'dashboard.feature1': 'Crop Recommendation based on soil and weather',
            'dashboard.feature2': 'Yield Prediction with confidence intervals',
            'dashboard.feature3': 'Price Forecasting for commodities',
            'dashboard.feature4': 'Risk Assessment and mitigation',
            'dashboard.feature5': 'Portfolio Optimization using NSGA-II',
            'dashboard.voice_assistant': 'Voice Assistant',
            'dashboard.voice_instruction': 'Click the microphone icon and speak commands like "recommend crop" or "predict yield"',

            // Crop Recommendation
            'crop.title': 'Crop Recommendation Engine',
            'crop.description': 'Get AI-powered crop recommendations based on soil nutrients and weather conditions',
            'crop.nitrogen': 'Nitrogen (N)',
            'crop.phosphorus': 'Phosphorus (P)',
            'crop.potassium': 'Potassium (K)',
            'crop.temperature': 'Temperature (°C)',
            'crop.humidity': 'Humidity (%)',
            'crop.ph': 'Soil pH',
            'crop.rainfall': 'Rainfall (mm)',
            'crop.recommended': 'Recommended Crop',
            'crop.confidence': 'Confidence',
            'crop.alternatives': 'Alternative Crops',

            // Yield Prediction
            'yield.title': 'Yield Prediction Engine',
            'yield.description': 'Predict crop yield with confidence intervals using machine learning',
            'yield.crop_type': 'Crop Type',
            'yield.soil_n': 'Soil Nitrogen',
            'yield.soil_p': 'Soil Phosphorus',
            'yield.soil_k': 'Soil Potassium',
            'yield.soil_ph': 'Soil pH',
            'yield.organic_carbon': 'Organic Carbon (%)',
            'yield.ndvi': 'NDVI (Vegetation Index)',
            'yield.evi': 'EVI (Enhanced Vegetation Index)',
            'yield.predicted_yield': 'Predicted Yield',
            'yield.confidence_interval': 'Confidence Interval',
            'yield.kg_per_ha': 'kg/ha',

            // Price Forecasting
            'price.title': 'Price Forecasting Engine',
            'price.description': 'Forecast commodity prices using Prophet, XGBoost and Bi-LSTM ensemble',
            'price.commodity': 'Commodity',
            'price.periods': 'Forecast Periods (months)',
            'price.forecast': 'Price Forecast',
            'price.current_price': 'Current Price',
            'price.forecasted_price': 'Forecasted Price',
            'price.trend': 'Trend',
            'price.accuracy': 'Model Accuracy',

            // Risk Assessment
            'risk.title': 'Risk Assessment Engine',
            'risk.description': 'Assess composite agricultural risks and get mitigation recommendations',
            'risk.crop_type': 'Crop Type',
            'risk.temperature': 'Temperature (°C)',
            'risk.rainfall': 'Rainfall (mm)',
            'risk.price_volatility': 'Price Volatility (%)',
            'risk.soil_ph': 'Soil pH',
            'risk.organic_carbon': 'Organic Carbon (%)',
            'risk.composite_risk': 'Composite Risk Score',
            'risk.climate_risk': 'Climate Risk',
            'risk.market_risk': 'Market Risk',
            'risk.pest_risk': 'Pest/Disease Risk',
            'risk.soil_risk': 'Soil Degradation Risk',
            'risk.water_risk': 'Water Scarcity Risk',
            'risk.mitigation': 'Mitigation Recommendations',

            // Portfolio Optimization
            'portfolio.title': 'Portfolio Optimization',
            'portfolio.description': 'Optimize crop portfolio using NSGA-II multi-objective optimization',
            'portfolio.crops': 'Select Crops',
            'portfolio.budget': 'Budget Constraint (₹)',
            'portfolio.land': 'Land Area (hectares)',
            'portfolio.water': 'Water Availability (mm)',
            'portfolio.labor': 'Labor Availability (person-days)',
            'portfolio.optimized_portfolio': 'Optimized Portfolio',
            'portfolio.expected_income': 'Expected Income',
            'portfolio.risk_score': 'Risk Score',
            'portfolio.water_usage': 'Water Usage',
            'portfolio.pareto_front': 'Pareto Front Solutions',

            // Settings
            'settings.title': 'Settings',
            'settings.language': 'Language',
            'settings.theme': 'Theme',
            'settings.notifications': 'Notifications',
            'settings.voice_commands': 'Voice Commands',
            'settings.api_endpoint': 'API Endpoint',
            'settings.save': 'Save Settings',

            // Voice Assistant
            'voice.listening': 'Listening...',
            'voice.speak_now': 'Speak now',
            'voice.stop': 'Stop',
            'voice.commands': 'Available Commands',
            'voice.command1': '"recommend crop" - Open crop recommendation',
            'voice.command2': '"predict yield" - Open yield prediction',
            'voice.command3': '"forecast price" - Open price forecasting',
            'voice.command4': '"assess risk" - Open risk assessment',
            'voice.command5': '"optimize portfolio" - Open portfolio optimization',
        }
    },
    hi: {
        translation: {
            // Hindi translations (simplified)
            'nav.dashboard': 'डैशबोर्ड',
            'nav.crop_recommendation': 'फसल सिफारिश',
            'nav.yield_prediction': 'उपज पूर्वानुमान',
            'nav.price_forecasting': 'मूल्य पूर्वानुमान',
            'nav.risk_assessment': 'जोखिम आकलन',
            'nav.portfolio_optimization': 'पोर्टफोलियो अनुकूलन',
            'common.submit': 'जमा करें',
            'common.predict': 'पूर्वानुमान करें',
            'dashboard.title': 'कृषि आय एआई डैशबोर्ड',
        }
    }
};

i18n
    .use(initReactI18next)
    .init({
        resources,
        lng: 'en', // default language
        fallbackLng: 'en',
        interpolation: {
            escapeValue: false, // react already safes from xss
        },
    });

export default i18n;