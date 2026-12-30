import React, { useState, useEffect, useRef } from 'react';
import {
    Fab,
    Box,
    Typography,
    Paper,
    IconButton,
    CircularProgress,
    Chip,
    Alert,
    Snackbar,
} from '@mui/material';
import {
    Mic,
    MicOff,
    VolumeUp,
    Close,
    Translate,
    HelpOutline,
} from '@mui/icons-material';
import { useTranslation } from 'react-i18next';

const VoiceAssistant = () => {
    const { t, i18n } = useTranslation();
    const [isListening, setIsListening] = useState(false);
    const [transcript, setTranscript] = useState('');
    const [response, setResponse] = useState('');
    const [isProcessing, setIsProcessing] = useState(false);
    const [isOpen, setIsOpen] = useState(false);
    const [error, setError] = useState('');
    const [language, setLanguage] = useState('en');
    const recognitionRef = useRef(null);

    // Initialize speech recognition
    useEffect(() => {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            recognitionRef.current = new SpeechRecognition();
            recognitionRef.current.continuous = false;
            recognitionRef.current.interimResults = true;
            recognitionRef.current.lang = language === 'hi' ? 'hi-IN' : 'en-US';

            recognitionRef.current.onresult = (event) => {
                const current = event.resultIndex;
                const transcriptText = event.results[current][0].transcript;
                setTranscript(transcriptText);
            };

            recognitionRef.current.onend = () => {
                setIsListening(false);
                if (transcript.trim()) {
                    processVoiceCommand(transcript);
                }
            };

            recognitionRef.current.onerror = (event) => {
                console.error('Speech recognition error:', event.error);
                setError(t('voiceAssistant.recognitionError'));
                setIsListening(false);
            };
        } else {
            setError(t('voiceAssistant.notSupported'));
        }

        return () => {
            if (recognitionRef.current) {
                recognitionRef.current.stop();
            }
        };
    }, [language, t]);

    const toggleListening = () => {
        if (!recognitionRef.current) {
            setError(t('voiceAssistant.notSupported'));
            return;
        }

        if (isListening) {
            recognitionRef.current.stop();
            setIsListening(false);
        } else {
            setTranscript('');
            setResponse('');
            setError('');
            recognitionRef.current.lang = language === 'hi' ? 'hi-IN' : 'en-US';
            recognitionRef.current.start();
            setIsListening(true);
        }
    };

    const processVoiceCommand = async (command) => {
        setIsProcessing(true);
        setResponse('');

        try {
            // Map common voice commands to actions
            const lowerCommand = command.toLowerCase();
            let actionResponse = '';

            if (lowerCommand.includes('crop') && lowerCommand.includes('recommend')) {
                actionResponse = t('voiceAssistant.responses.cropRecommendation');
            } else if (lowerCommand.includes('yield') && lowerCommand.includes('predict')) {
                actionResponse = t('voiceAssistant.responses.yieldPrediction');
            } else if (lowerCommand.includes('price') && lowerCommand.includes('forecast')) {
                actionResponse = t('voiceAssistant.responses.priceForecasting');
            } else if (lowerCommand.includes('risk') && lowerCommand.includes('assess')) {
                actionResponse = t('voiceAssistant.responses.riskAssessment');
            } else if (lowerCommand.includes('help') || lowerCommand.includes('what can you do')) {
                actionResponse = t('voiceAssistant.responses.help');
            } else if (lowerCommand.includes('language') || lowerCommand.includes('भाषा')) {
                const newLang = language === 'en' ? 'hi' : 'en';
                setLanguage(newLang);
                i18n.changeLanguage(newLang);
                actionResponse = t('voiceAssistant.responses.languageChanged');
            } else {
                actionResponse = t('voiceAssistant.responses.default');
            }

            // Simulate API call delay
            await new Promise(resolve => setTimeout(resolve, 1000));
            setResponse(actionResponse);
            speakResponse(actionResponse);
        } catch (err) {
            console.error('Error processing command:', err);
            setError(t('voiceAssistant.processingError'));
        } finally {
            setIsProcessing(false);
        }
    };

    const speakResponse = (text) => {
        if ('speechSynthesis' in window) {
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = language === 'hi' ? 'hi-IN' : 'en-US';
            utterance.rate = 0.9;
            utterance.pitch = 1;
            window.speechSynthesis.speak(utterance);
        }
    };

    const toggleAssistant = () => {
        setIsOpen(!isOpen);
    };

    const handleCloseError = () => {
        setError('');
    };

    return (
        <>
            <Fab
                color="primary"
                aria-label="voice assistant"
                onClick={toggleAssistant}
                sx={{
                    position: 'fixed',
                    bottom: 24,
                    right: 24,
                    zIndex: 1000,
                    backgroundColor: '#2E7D32',
                    '&:hover': {
                        backgroundColor: '#1B5E20',
                    },
                }}
            >
                {isOpen ? <Close /> : <VolumeUp />}
            </Fab>

            {isOpen && (
                <Paper
                    elevation={6}
                    sx={{
                        position: 'fixed',
                        bottom: 90,
                        right: 24,
                        width: 350,
                        maxWidth: '90vw',
                        zIndex: 999,
                        p: 3,
                        borderRadius: 2,
                        backgroundColor: 'background.paper',
                    }}
                >
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#2E7D32' }}>
                            {t('voiceAssistant.title')}
                        </Typography>
                        <Box sx={{ display: 'flex', gap: 1 }}>
                            <Chip
                                label={language === 'en' ? 'English' : 'हिंदी'}
                                icon={<Translate />}
                                size="small"
                                onClick={() => {
                                    const newLang = language === 'en' ? 'hi' : 'en';
                                    setLanguage(newLang);
                                    i18n.changeLanguage(newLang);
                                }}
                            />
                            <IconButton size="small">
                                <HelpOutline />
                            </IconButton>
                        </Box>
                    </Box>

                    <Box sx={{ mb: 3 }}>
                        <Typography variant="body2" color="text.secondary" gutterBottom>
                            {t('voiceAssistant.instructions')}
                        </Typography>
                        <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1, mt: 1 }}>
                            <Chip label={t('voiceAssistant.commands.cropRecommendation')} size="small" />
                            <Chip label={t('voiceAssistant.commands.yieldPrediction')} size="small" />
                            <Chip label={t('voiceAssistant.commands.priceForecasting')} size="small" />
                            <Chip label={t('voiceAssistant.commands.languageChange')} size="small" />
                        </Box>
                    </Box>

                    <Box sx={{ mb: 3 }}>
                        <Typography variant="subtitle2" gutterBottom sx={{ fontWeight: 'bold' }}>
                            {t('voiceAssistant.yourCommand')}
                        </Typography>
                        <Paper
                            variant="outlined"
                            sx={{
                                p: 2,
                                minHeight: 60,
                                backgroundColor: isListening ? 'rgba(46, 125, 50, 0.05)' : 'transparent',
                                borderColor: isListening ? '#2E7D32' : 'divider',
                            }}
                        >
                            {transcript || t('voiceAssistant.speakNow')}
                            {isListening && (
                                <Box sx={{ display: 'flex', alignItems: 'center', mt: 1 }}>
                                    <CircularProgress size={16} sx={{ mr: 1 }} />
                                    <Typography variant="caption" color="text.secondary">
                                        {t('voiceAssistant.listening')}
                                    </Typography>
                                </Box>
                            )}
                        </Paper>
                    </Box>

                    {response && (
                        <Box sx={{ mb: 3 }}>
                            <Typography variant="subtitle2" gutterBottom sx={{ fontWeight: 'bold' }}>
                                {t('voiceAssistant.response')}
                            </Typography>
                            <Paper
                                variant="outlined"
                                sx={{
                                    p: 2,
                                    backgroundColor: 'rgba(46, 125, 50, 0.05)',
                                    borderColor: '#2E7D32',
                                }}
                            >
                                <Typography variant="body2">{response}</Typography>
                            </Paper>
                        </Box>
                    )}

                    <Box sx={{ display: 'flex', justifyContent: 'center', gap: 2 }}>
                        <Fab
                            color={isListening ? 'error' : 'primary'}
                            aria-label={isListening ? t('voiceAssistant.stopListening') : t('voiceAssistant.startListening')}
                            onClick={toggleListening}
                            disabled={isProcessing}
                            sx={{
                                backgroundColor: isListening ? '#f44336' : '#2E7D32',
                                '&:hover': {
                                    backgroundColor: isListening ? '#d32f2f' : '#1B5E20',
                                },
                            }}
                        >
                            {isListening ? <MicOff /> : <Mic />}
                        </Fab>
                    </Box>

                    {isProcessing && (
                        <Box sx={{ display: 'flex', justifyContent: 'center', mt: 2 }}>
                            <CircularProgress size={24} />
                            <Typography variant="caption" sx={{ ml: 1 }}>
                                {t('voiceAssistant.processing')}
                            </Typography>
                        </Box>
                    )}
                </Paper>
            )}

            <Snackbar
                open={!!error}
                autoHideDuration={6000}
                onClose={handleCloseError}
                anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
            >
                <Alert onClose={handleCloseError} severity="error" sx={{ width: '100%' }}>
                    {error}
                </Alert>
            </Snackbar>
        </>
    );
};

export default VoiceAssistant;