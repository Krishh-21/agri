import React from 'react';
import { Drawer, List, ListItem, ListItemIcon, ListItemText, Divider, Box, useTheme } from '@mui/material';
import DashboardIcon from '@mui/icons-material/Dashboard';
import GrassIcon from '@mui/icons-material/Grass';
import TrendingUpIcon from '@mui/icons-material/TrendingUp';
import AttachMoneyIcon from '@mui/icons-material/AttachMoney';
import WarningIcon from '@mui/icons-material/Warning';
import OptimizationIcon from '@mui/icons-material/AutoGraph';
import SettingsIcon from '@mui/icons-material/Settings';
import { useTranslation } from 'react-i18next';

const drawerWidth = 240;

const Sidebar = ({ open, onClose }) => {
    const { t } = useTranslation();
    const theme = useTheme();

    const menuItems = [
        { key: 'dashboard', label: t('nav.dashboard'), icon: <DashboardIcon /> },
        { key: 'crop_recommendation', label: t('nav.crop_recommendation'), icon: <GrassIcon /> },
        { key: 'yield_prediction', label: t('nav.yield_prediction'), icon: <TrendingUpIcon /> },
        { key: 'price_forecasting', label: t('nav.price_forecasting'), icon: <AttachMoneyIcon /> },
        { key: 'risk_assessment', label: t('nav.risk_assessment'), icon: <WarningIcon /> },
        { key: 'portfolio_optimization', label: t('nav.portfolio_optimization'), icon: <OptimizationIcon /> },
        { key: 'settings', label: t('nav.settings'), icon: <SettingsIcon /> },
    ];

    return (
        <Drawer
            variant="temporary"
            open={open}
            onClose={onClose}
            ModalProps={{
                keepMounted: true, // Better open performance on mobile.
            }}
            sx={{
                display: { xs: 'block', md: 'none' },
                '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
            }}
        >
            <Box sx={{ overflow: 'auto' }}>
                <List>
                    {menuItems.map((item) => (
                        <ListItem button key={item.key}>
                            <ListItemIcon sx={{ color: theme.palette.primary.main }}>
                                {item.icon}
                            </ListItemIcon>
                            <ListItemText primary={item.label} />
                        </ListItem>
                    ))}
                </List>
                <Divider />
            </Box>
        </Drawer>
    );
};

export default Sidebar;