import React, { useState } from 'react';
import { AppBar, Toolbar, Typography, IconButton, Menu, MenuItem, Box, Button, useTheme, useMediaQuery } from '@mui/material';
import MenuIcon from '@mui/icons-material/Menu';
import AgricultureIcon from '@mui/icons-material/Agriculture';
import LanguageIcon from '@mui/icons-material/Language';
import { useTranslation } from 'react-i18next';

const Navbar = ({ onMenuClick }) => {
    const { t, i18n } = useTranslation();
    const [anchorEl, setAnchorEl] = useState(null);
    const [languageAnchor, setLanguageAnchor] = useState(null);
    const theme = useTheme();
    const isMobile = useMediaQuery(theme.breakpoints.down('md'));

    const handleMenuClick = (event) => {
        setAnchorEl(event.currentTarget);
    };

    const handleMenuClose = () => {
        setAnchorEl(null);
    };

    const handleLanguageClick = (event) => {
        setLanguageAnchor(event.currentTarget);
    };

    const handleLanguageClose = () => {
        setLanguageAnchor(null);
    };

    const changeLanguage = (lng) => {
        i18n.changeLanguage(lng);
        handleLanguageClose();
    };

    const navItems = [
        { key: 'dashboard', label: t('nav.dashboard') },
        { key: 'crop_recommendation', label: t('nav.crop_recommendation') },
        { key: 'yield_prediction', label: t('nav.yield_prediction') },
        { key: 'price_forecasting', label: t('nav.price_forecasting') },
        { key: 'risk_assessment', label: t('nav.risk_assessment') },
        { key: 'portfolio_optimization', label: t('nav.portfolio_optimization') },
    ];

    return (
        <AppBar position="fixed" sx={{ zIndex: theme.zIndex.drawer + 1, background: 'linear-gradient(135deg, #2c3e50 0%, #3498db 100%)' }}>
            <Toolbar>
                <IconButton
                    color="inherit"
                    aria-label="open drawer"
                    edge="start"
                    onClick={onMenuClick}
                    sx={{ mr: 2 }}
                >
                    <MenuIcon />
                </IconButton>

                <AgricultureIcon sx={{ mr: 2 }} />

                <Typography variant="h6" noWrap component="div" sx={{ flexGrow: 1 }}>
                    {t('dashboard.title')}
                </Typography>

                {/* Language Selector */}
                <IconButton
                    color="inherit"
                    aria-label="change language"
                    onClick={handleLanguageClick}
                    sx={{ mr: 2 }}
                >
                    <LanguageIcon />
                </IconButton>
                <Menu
                    anchorEl={languageAnchor}
                    open={Boolean(languageAnchor)}
                    onClose={handleLanguageClose}
                >
                    <MenuItem onClick={() => changeLanguage('en')}>English</MenuItem>
                    <MenuItem onClick={() => changeLanguage('hi')}>हिन्दी (Hindi)</MenuItem>
                </Menu>

                {/* Navigation Menu for mobile */}
                {isMobile ? (
                    <>
                        <IconButton
                            color="inherit"
                            aria-label="menu"
                            onClick={handleMenuClick}
                        >
                            <MenuIcon />
                        </IconButton>
                        <Menu
                            anchorEl={anchorEl}
                            open={Boolean(anchorEl)}
                            onClose={handleMenuClose}
                        >
                            {navItems.map((item) => (
                                <MenuItem key={item.key} onClick={handleMenuClose}>
                                    {item.label}
                                </MenuItem>
                            ))}
                        </Menu>
                    </>
                ) : (
                    // Navigation buttons for desktop
                    <Box sx={{ display: 'flex', gap: 1 }}>
                        {navItems.map((item) => (
                            <Button
                                key={item.key}
                                color="inherit"
                                sx={{
                                    textTransform: 'none',
                                    '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.1)' }
                                }}
                            >
                                {item.label}
                            </Button>
                        ))}
                    </Box>
                )}
            </Toolbar>
        </AppBar>
    );
};

export default Navbar;