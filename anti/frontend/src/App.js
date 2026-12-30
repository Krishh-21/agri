import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import Box from '@mui/material/Box';

// Import components
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import Footer from './components/Footer';

// Import pages
import Dashboard from './pages/Dashboard';
import CropRecommendation from './pages/CropRecommendation';
import YieldPrediction from './pages/YieldPrediction';
import PriceForecasting from './pages/PriceForecasting';
import RiskAssessment from './pages/RiskAssessment';
import PortfolioOptimization from './pages/PortfolioOptimization';
import Settings from './pages/Settings';
import VoiceAssistant from './components/VoiceAssistant';

// Create theme
const theme = createTheme({
    palette: {
        primary: {
            main: '#4caf50',
            light: '#80e27e',
            dark: '#087f23',
        },
        secondary: {
            main: '#ff9800',
            light: '#ffc947',
            dark: '#c66900',
        },
        background: {
            default: '#f5f5f5',
            paper: '#ffffff',
        },
    },
    typography: {
        fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
        h4: {
            fontWeight: 600,
        },
        h5: {
            fontWeight: 500,
        },
    },
    shape: {
        borderRadius: 8,
    },
});

function App() {
    const [sidebarOpen, setSidebarOpen] = React.useState(true);
    const [language, setLanguage] = React.useState('en');

    const toggleSidebar = () => {
        setSidebarOpen(!sidebarOpen);
    };

    return (
        <ThemeProvider theme={theme}>
            <CssBaseline />
            <Router>
                <Box sx={{ display: 'flex', minHeight: '100vh' }}>
                    <Navbar
                        sidebarOpen={sidebarOpen}
                        toggleSidebar={toggleSidebar}
                        language={language}
                        setLanguage={setLanguage}
                    />
                    <Sidebar open={sidebarOpen} />
                    <Box
                        component="main"
                        sx={{
                            flexGrow: 1,
                            p: 3,
                            marginTop: '64px',
                            marginLeft: sidebarOpen ? '240px' : '0px',
                            transition: theme.transitions.create('margin', {
                                easing: theme.transitions.easing.sharp,
                                duration: theme.transitions.duration.leavingScreen,
                            }),
                            width: `calc(100% - ${sidebarOpen ? 240 : 0}px)`,
                        }}
                    >
                        <Routes>
                            <Route path="/" element={<Navigate to="/dashboard" />} />
                            <Route path="/dashboard" element={<Dashboard />} />
                            <Route path="/crop-recommendation" element={<CropRecommendation />} />
                            <Route path="/yield-prediction" element={<YieldPrediction />} />
                            <Route path="/price-forecasting" element={<PriceForecasting />} />
                            <Route path="/risk-assessment" element={<RiskAssessment />} />
                            <Route path="/portfolio-optimization" element={<PortfolioOptimization />} />
                            <Route path="/settings" element={<Settings />} />
                        </Routes>
                        <Footer />
                    </Box>
                    <VoiceAssistant />
                </Box>
            </Router>
        </ThemeProvider>
    );
}

export default App;