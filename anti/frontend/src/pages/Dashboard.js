import React, { useState, useEffect } from 'react';
import {
    Grid,
    Paper,
    Typography,
    Box,
    Card,
    CardContent,
    CardActions,
    Button,
    LinearProgress,
    Chip,
    Avatar,
    IconButton,
    Divider,
    List,
    ListItem,
    ListItemText,
    ListItemIcon,
} from '@mui/material';
import {
    TrendingUp,
    TrendingDown,
    Agriculture,
    WaterDrop,
    Thermostat,
    MonetizationOn,
    Security,
    Notifications,
    MoreVert,
    CheckCircle,
    Warning,
    Error as ErrorIcon,
    CalendarToday,
    LocationOn,
} from '@mui/icons-material';
import { useTranslation } from 'react-i18next';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar } from 'recharts';

const Dashboard = () => {
    const { t } = useTranslation();
    const [stats, setStats] = useState({
        totalPredictions: 0,
        accuracy: 0,
        activeUsers: 0,
        revenue: 0,
    });
    const [recentActivities, setRecentActivities] = useState([]);
    const [cropPerformance, setCropPerformance] = useState([]);
    const [weatherData, setWeatherData] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchDashboardData();
    }, []);

    const fetchDashboardData = async () => {
        try {
            // Simulate API calls
            await new Promise(resolve => setTimeout(resolve, 1000));

            // Mock data
            setStats({
                totalPredictions: 1247,
                accuracy: 92.5,
                activeUsers: 342,
                revenue: 125000,
            });

            setRecentActivities([
                { id: 1, user: 'Rajesh Kumar', action: 'crop_recommendation', crop: 'Wheat', time: '2 hours ago', status: 'success' },
                { id: 2, user: 'Priya Sharma', action: 'yield_prediction', crop: 'Rice', time: '4 hours ago', status: 'success' },
                { id: 3, user: 'Amit Patel', action: 'price_forecast', commodity: 'Cotton', time: '6 hours ago', status: 'warning' },
                { id: 4, user: 'Sneha Reddy', action: 'risk_assessment', crop: 'Soybean', time: '1 day ago', status: 'success' },
                { id: 5, user: 'Vikram Singh', action: 'portfolio_optimization', crops: ['Maize', 'Tomato'], time: '2 days ago', status: 'error' },
            ]);

            setCropPerformance([
                { name: 'Wheat', yield: 4200, price: 2100, risk: 0.2 },
                { name: 'Rice', yield: 3800, price: 2400, risk: 0.3 },
                { name: 'Maize', yield: 5200, price: 1800, risk: 0.15 },
                { name: 'Cotton', yield: 2800, price: 6300, risk: 0.4 },
                { name: 'Soybean', yield: 3200, price: 4500, risk: 0.25 },
                { name: 'Tomato', yield: 4800, price: 3200, risk: 0.35 },
            ]);

            setWeatherData([
                { day: 'Mon', temp: 28, rainfall: 12, humidity: 65 },
                { day: 'Tue', temp: 30, rainfall: 8, humidity: 60 },
                { day: 'Wed', temp: 32, rainfall: 5, humidity: 55 },
                { day: 'Thu', temp: 31, rainfall: 10, humidity: 62 },
                { day: 'Fri', temp: 29, rainfall: 15, humidity: 68 },
                { day: 'Sat', temp: 27, rainfall: 20, humidity: 72 },
                { day: 'Sun', temp: 26, rainfall: 18, humidity: 70 },
            ]);
        } catch (error) {
            console.error('Error fetching dashboard data:', error);
        } finally {
            setLoading(false);
        }
    };

    const StatCard = ({ title, value, icon, color, trend, subtitle }) => (
        <Card sx={{ height: '100%' }}>
            <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                    <Box>
                        <Typography color="text.secondary" variant="body2" gutterBottom>
                            {title}
                        </Typography>
                        <Typography variant="h4" component="div" sx={{ fontWeight: 'bold', color }}>
                            {value}
                            {title.includes('Accuracy') && '%'}
                            {title.includes('Revenue') && ' ₹'}
                        </Typography>
                        {subtitle && (
                            <Typography variant="body2" color="text.secondary">
                                {subtitle}
                            </Typography>
                        )}
                    </Box>
                    <Avatar sx={{ bgcolor: `${color}20`, color }}>
                        {icon}
                    </Avatar>
                </Box>
                {trend && (
                    <Box sx={{ display: 'flex', alignItems: 'center', mt: 2 }}>
                        {trend > 0 ? (
                            <TrendingUp sx={{ color: 'success.main', mr: 0.5 }} />
                        ) : (
                            <TrendingDown sx={{ color: 'error.main', mr: 0.5 }} />
                        )}
                        <Typography variant="body2" color={trend > 0 ? 'success.main' : 'error.main'}>
                            {trend > 0 ? '+' : ''}{trend}% from last month
                        </Typography>
                    </Box>
                )}
            </CardContent>
        </Card>
    );

    const getStatusIcon = (status) => {
        switch (status) {
            case 'success':
                return <CheckCircle sx={{ color: 'success.main' }} />;
            case 'warning':
                return <Warning sx={{ color: 'warning.main' }} />;
            case 'error':
                return <ErrorIcon sx={{ color: 'error.main' }} />;
            default:
                return <CheckCircle sx={{ color: 'success.main' }} />;
        }
    };

    if (loading) {
        return (
            <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '50vh' }}>
                <LinearProgress sx={{ width: '50%' }} />
            </Box>
        );
    }

    return (
        <Box sx={{ flexGrow: 1, p: 3 }}>
            <Typography variant="h4" gutterBottom sx={{ fontWeight: 'bold', color: '#2E7D32', mb: 4 }}>
                {t('dashboard.title')}
            </Typography>

            {/* Stats Cards */}
            <Grid container spacing={3} sx={{ mb: 4 }}>
                <Grid item xs={12} sm={6} md={3}>
                    <StatCard
                        title={t('dashboard.totalPredictions')}
                        value={stats.totalPredictions}
                        icon={<Agriculture />}
                        color="#2E7D32"
                        trend={12.5}
                    />
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <StatCard
                        title={t('dashboard.modelAccuracy')}
                        value={stats.accuracy}
                        icon={<Security />}
                        color="#1976D2"
                        trend={2.3}
                        subtitle="Average across all models"
                    />
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <StatCard
                        title={t('dashboard.activeUsers')}
                        value={stats.activeUsers}
                        icon={<Notifications />}
                        color="#9C27B0"
                        trend={8.7}
                    />
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <StatCard
                        title={t('dashboard.revenue')}
                        value={stats.revenue.toLocaleString()}
                        icon={<MonetizationOn />}
                        color="#ED6C02"
                        trend={15.2}
                    />
                </Grid>
            </Grid>

            {/* Charts and Data */}
            <Grid container spacing={3}>
                {/* Crop Performance Chart */}
                <Grid item xs={12} md={8}>
                    <Paper sx={{ p: 3, height: '100%' }}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('dashboard.cropPerformance')}
                        </Typography>
                        <Box sx={{ height: 300, mt: 2 }}>
                            <ResponsiveContainer width="100%" height="100%">
                                <BarChart data={cropPerformance}>
                                    <CartesianGrid strokeDasharray="3 3" />
                                    <XAxis dataKey="name" />
                                    <YAxis yAxisId="left" />
                                    <YAxis yAxisId="right" orientation="right" />
                                    <Tooltip />
                                    <Bar yAxisId="left" dataKey="yield" fill="#2E7D32" name="Yield (kg/ha)" />
                                    <Bar yAxisId="right" dataKey="price" fill="#1976D2" name="Price (₹/quintal)" />
                                </BarChart>
                            </ResponsiveContainer>
                        </Box>
                        <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 2 }}>
                            <Chip icon={<Agriculture />} label="Best Yield: Maize" color="success" size="small" />
                            <Chip icon={<MonetizationOn />} label="Highest Price: Cotton" color="primary" size="small" />
                            <Chip icon={<Security />} label="Lowest Risk: Maize" color="warning" size="small" />
                        </Box>
                    </Paper>
                </Grid>

                {/* Weather Forecast */}
                <Grid item xs={12} md={4}>
                    <Paper sx={{ p: 3, height: '100%' }}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('dashboard.weatherForecast')}
                        </Typography>
                        <Box sx={{ height: 250, mt: 2 }}>
                            <ResponsiveContainer width="100%" height="100%">
                                <LineChart data={weatherData}>
                                    <CartesianGrid strokeDasharray="3 3" />
                                    <XAxis dataKey="day" />
                                    <YAxis />
                                    <Tooltip />
                                    <Line type="monotone" dataKey="temp" stroke="#FF9800" name="Temperature (°C)" />
                                    <Line type="monotone" dataKey="rainfall" stroke="#2196F3" name="Rainfall (mm)" />
                                </LineChart>
                            </ResponsiveContainer>
                        </Box>
                        <Box sx={{ display: 'flex', alignItems: 'center', mt: 2 }}>
                            <LocationOn sx={{ mr: 1, color: 'text.secondary' }} />
                            <Typography variant="body2" color="text.secondary">
                                {t('dashboard.location')}: Punjab, India
                            </Typography>
                        </Box>
                    </Paper>
                </Grid>

                {/* Recent Activities */}
                <Grid item xs={12} md={6}>
                    <Paper sx={{ p: 3 }}>
                        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                            <Typography variant="h6" sx={{ fontWeight: 'bold' }}>
                                {t('dashboard.recentActivities')}
                            </Typography>
                            <IconButton size="small">
                                <MoreVert />
                            </IconButton>
                        </Box>
                        <List>
                            {recentActivities.map((activity) => (
                                <React.Fragment key={activity.id}>
                                    <ListItem>
                                        <ListItemIcon>
                                            {getStatusIcon(activity.status)}
                                        </ListItemIcon>
                                        <ListItemText
                                            primary={
                                                <Typography variant="body2" sx={{ fontWeight: 'medium' }}>
                                                    {activity.user} - {t(`dashboard.actions.${activity.action}`)}
                                                </Typography>
                                            }
                                            secondary={
                                                <Box sx={{ display: 'flex', alignItems: 'center', mt: 0.5 }}>
                                                    <CalendarToday sx={{ fontSize: 14, mr: 0.5 }} />
                                                    <Typography variant="caption" color="text.secondary">
                                                        {activity.time}
                                                    </Typography>
                                                    {activity.crop && (
                                                        <Chip label={activity.crop} size="small" sx={{ ml: 1 }} />
                                                    )}
                                                </Box>
                                            }
                                        />
                                    </ListItem>
                                    <Divider component="li" />
                                </React.Fragment>
                            ))}
                        </List>
                        <Button fullWidth sx={{ mt: 2 }}>
                            {t('dashboard.viewAllActivities')}
                        </Button>
                    </Paper>
                </Grid>

                {/* Quick Actions */}
                <Grid item xs={12} md={6}>
                    <Paper sx={{ p: 3 }}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('dashboard.quickActions')}
                        </Typography>
                        <Grid container spacing={2} sx={{ mt: 1 }}>
                            <Grid item xs={6}>
                                <Card sx={{ textAlign: 'center', cursor: 'pointer', '&:hover': { boxShadow: 6 } }}>
                                    <CardContent>
                                        <Agriculture sx={{ fontSize: 40, color: '#2E7D32', mb: 1 }} />
                                        <Typography variant="subtitle1" gutterBottom>
                                            {t('dashboard.getCropRecommendation')}
                                        </Typography>
                                    </CardContent>
                                    <CardActions>
                                        <Button fullWidth size="small">
                                            {t('dashboard.start')}
                                        </Button>
                                    </CardActions>
                                </Card>
                            </Grid>
                            <Grid item xs={6}>
                                <Card sx={{ textAlign: 'center', cursor: 'pointer', '&:hover': { boxShadow: 6 } }}>
                                    <CardContent>
                                        <WaterDrop sx={{ fontSize: 40, color: '#2196F3', mb: 1 }} />
                                        <Typography variant="subtitle1" gutterBottom>
                                            {t('dashboard.predictYield')}
                                        </Typography>
                                    </CardContent>
                                    <CardActions>
                                        <Button fullWidth size="small">
                                            {t('dashboard.start')}
                                        </Button>
                                    </CardActions>
                                </Card>
                            </Grid>
                            <Grid item xs={6}>
                                <Card sx={{ textAlign: 'center', cursor: 'pointer', '&:hover': { boxShadow: 6 } }}>
                                    <CardContent>
                                        <Thermostat sx={{ fontSize: 40, color: '#FF9800', mb: 1 }} />
                                        <Typography variant="subtitle1" gutterBottom>
                                            {t('dashboard.forecastPrice')}
                                        </Typography>
                                    </CardContent>
                                    <CardActions>
                                        <Button fullWidth size="small">
                                            {t('dashboard.start')}
                                        </Button>
                                    </CardActions>
                                </Card>
                            </Grid>
                            <Grid item xs={6}>
                                <Card sx={{ textAlign: 'center', cursor: 'pointer', '&:hover': { boxShadow: 6 } }}>
                                    <CardContent>
                                        <Security sx={{ fontSize: 40, color: '#9C27B0', mb: 1 }} />
                                        <Typography variant="subtitle1" gutterBottom>
                                            {t('dashboard.assessRisk')}
                                        </Typography>
                                    </CardContent>
                                    <CardActions>
                                        <Button fullWidth size="small">
                                            {t('dashboard.start')}
                                        </Button>
                                    </CardActions>
                                </Card>
                            </Grid>
                        </Grid>
                    </Paper>
                </Grid>
            </Grid>
        </Box>
    );
};

export default Dashboard;