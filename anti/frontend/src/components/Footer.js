import React from 'react';
import { Box, Container, Typography, Link, IconButton, Grid } from '@mui/material';
import { Facebook, Twitter, LinkedIn, GitHub, Email } from '@mui/icons-material';
import { useTranslation } from 'react-i18next';

const Footer = () => {
    const { t } = useTranslation();

    return (
        <Box
            component="footer"
            sx={{
                backgroundColor: '#2E7D32',
                color: 'white',
                py: 4,
                mt: 'auto',
                borderTop: '1px solid rgba(255, 255, 255, 0.1)',
            }}
        >
            <Container maxWidth="lg">
                <Grid container spacing={4}>
                    <Grid item xs={12} md={4}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('footer.title')}
                        </Typography>
                        <Typography variant="body2" paragraph>
                            {t('footer.description')}
                        </Typography>
                        <Box sx={{ display: 'flex', gap: 2 }}>
                            <IconButton
                                aria-label="Facebook"
                                sx={{ color: 'white', '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' } }}
                            >
                                <Facebook />
                            </IconButton>
                            <IconButton
                                aria-label="Twitter"
                                sx={{ color: 'white', '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' } }}
                            >
                                <Twitter />
                            </IconButton>
                            <IconButton
                                aria-label="LinkedIn"
                                sx={{ color: 'white', '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' } }}
                            >
                                <LinkedIn />
                            </IconButton>
                            <IconButton
                                aria-label="GitHub"
                                sx={{ color: 'white', '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' } }}
                            >
                                <GitHub />
                            </IconButton>
                            <IconButton
                                aria-label="Email"
                                sx={{ color: 'white', '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' } }}
                            >
                                <Email />
                            </IconButton>
                        </Box>
                    </Grid>

                    <Grid item xs={12} md={4}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('footer.quickLinks')}
                        </Typography>
                        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                            <Link href="/dashboard" color="inherit" underline="hover">
                                {t('footer.dashboard')}
                            </Link>
                            <Link href="/crop-recommendation" color="inherit" underline="hover">
                                {t('footer.cropRecommendation')}
                            </Link>
                            <Link href="/yield-prediction" color="inherit" underline="hover">
                                {t('footer.yieldPrediction')}
                            </Link>
                            <Link href="/price-forecasting" color="inherit" underline="hover">
                                {t('footer.priceForecasting')}
                            </Link>
                            <Link href="/risk-assessment" color="inherit" underline="hover">
                                {t('footer.riskAssessment')}
                            </Link>
                        </Box>
                    </Grid>

                    <Grid item xs={12} md={4}>
                        <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('footer.contact')}
                        </Typography>
                        <Typography variant="body2" paragraph>
                            {t('footer.address')}
                        </Typography>
                        <Typography variant="body2" paragraph>
                            {t('footer.email')}: farmer@example.com
                        </Typography>
                        <Typography variant="body2" paragraph>
                            {t('footer.phone')}: +91 98765 43210
                        </Typography>
                        <Typography variant="body2">
                            {t('footer.hours')}: 9:00 AM - 6:00 PM (IST)
                        </Typography>
                    </Grid>
                </Grid>

                <Box sx={{ mt: 4, pt: 3, borderTop: '1px solid rgba(255, 255, 255, 0.1)' }}>
                    <Grid container justifyContent="space-between" alignItems="center">
                        <Grid item>
                            <Typography variant="body2">
                                © {new Date().getFullYear()} {t('footer.copyright')}
                            </Typography>
                        </Grid>
                        <Grid item>
                            <Box sx={{ display: 'flex', gap: 3 }}>
                                <Link href="/privacy" color="inherit" underline="hover" variant="body2">
                                    {t('footer.privacy')}
                                </Link>
                                <Link href="/terms" color="inherit" underline="hover" variant="body2">
                                    {t('footer.terms')}
                                </Link>
                                <Link href="/cookies" color="inherit" underline="hover" variant="body2">
                                    {t('footer.cookies')}
                                </Link>
                            </Box>
                        </Grid>
                    </Grid>
                </Box>
            </Container>
        </Box>
    );
};

export default Footer;