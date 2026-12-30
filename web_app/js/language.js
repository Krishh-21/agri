// Language Management System
const translations = {
    en: {
        // Navigation
        home: "Home",
        cropRecommendation: "Crop Recommendation",
        yieldPredictor: "Yield Predictor",
        myFields: "My Fields",
        login: "Login",
        logout: "Logout",
        
        // Homepage
        heroTitle: "Agricultural Income Optimization System",
        heroSubtitle: "AI-powered crop recommendations and income optimization for Indian farmers",
        getStarted: "Get Started",
        learnMore: "Learn More",
        
        // Features
        feature1Title: "AI Crop Recommendation",
        feature1Desc: "Get intelligent crop suggestions based on soil conditions, weather data, and field analysis",
        feature2Title: "Income Optimization",
        feature2Desc: "Maximize your farm income with data-driven crop allocation and budget optimization",
        feature3Title: "Field Management",
        feature3Desc: "Track and manage multiple fields with detailed soil and weather data",
        feature4Title: "Yield Prediction",
        feature4Desc: "Predict crop yields and expected income before planting",
        
        // Messages
        loginRequired: "Please login to access this feature",
        welcome: "Welcome",
        selectLanguage: "Select Your Language",
        languageSaved: "Language preference saved"
    },
    hi: {
        home: "होम",
        cropRecommendation: "फसल सुझाव",
        incomeOptimizer: "आय अनुकूलन",
        myFields: "मेरे खेत",
        login: "लॉगिन",
        logout: "लॉगआउट",
        heroTitle: "कृषि आय अनुकूलन प्रणाली",
        heroSubtitle: "भारतीय किसानों के लिए AI-संचालित फसल सुझाव और आय अनुकूलन",
        getStarted: "शुरू करें",
        learnMore: "और जानें",
        feature1Title: "AI फसल सुझाव",
        feature1Desc: "मिट्टी की स्थिति, मौसम डेटा और खेत विश्लेषण के आधार पर बुद्धिमान फसल सुझाव प्राप्त करें",
        feature2Title: "आय अनुकूलन",
        feature2Desc: "डेटा-संचालित फसल आवंटन और बजट अनुकूलन के साथ अपनी कृषि आय को अधिकतम करें",
        feature3Title: "खेत प्रबंधन",
        feature3Desc: "विस्तृत मिट्टी और मौसम डेटा के साथ कई खेतों को ट्रैक और प्रबंधित करें",
        feature4Title: "उपज भविष्यवाणी",
        feature4Desc: "बुवाई से पहले फसल उपज और अपेक्षित आय की भविष्यवाणी करें",
        loginRequired: "कृपया इस सुविधा तक पहुंचने के लिए लॉगिन करें",
        welcome: "स्वागत है",
        selectLanguage: "अपनी भाषा चुनें",
        languageSaved: "भाषा वरीयता सहेजी गई"
    },
    mr: {
        home: "होम",
        cropRecommendation: "पिकाची शिफारस",
        incomeOptimizer: "उत्पन्न ऑप्टिमायझेशन",
        myFields: "माझी शेत",
        login: "लॉगिन",
        logout: "लॉगआउट",
        heroTitle: "कृषी उत्पन्न ऑप्टिमायझेशन सिस्टम",
        heroSubtitle: "भारतीय शेतकऱ्यांसाठी AI-चालित पिक शिफारस आणि उत्पन्न ऑप्टिमायझेशन",
        getStarted: "सुरू करा",
        learnMore: "अधिक जाणून घ्या",
        feature1Title: "AI पिक शिफारस",
        feature1Desc: "मातीच्या परिस्थिती, हवामान डेटा आणि शेत विश्लेषणावर आधारित बुद्धिमान पिक शिफारस मिळवा",
        feature2Title: "उत्पन्न ऑप्टिमायझेशन",
        feature2Desc: "डेटा-चालित पिक आवंटन आणि बजेट ऑप्टिमायझेशनसह आपले शेती उत्पन्न वाढवा",
        feature3Title: "शेत व्यवस्थापन",
        feature3Desc: "तपशीलवार माती आणि हवामान डेटासह अनेक शेतांचा मागोवा घ्या आणि व्यवस्थापन करा",
        feature4Title: "उत्पादन अंदाज",
        feature4Desc: "लागवड करण्यापूर्वी पिक उत्पादन आणि अपेक्षित उत्पन्नाचा अंदाज लावा",
        loginRequired: "कृपया या वैशिष्ट्यास प्रवेश करण्यासाठी लॉगिन करा",
        welcome: "स्वागत आहे",
        selectLanguage: "आपली भाषा निवडा",
        languageSaved: "भाषा प्राधान्य जतन केले"
    },
    ta: {
        home: "வீடு",
        cropRecommendation: "பயிர் பரிந்துரை",
        incomeOptimizer: "வருமான மேம்படுத்தல்",
        myFields: "எனது வயல்கள்",
        login: "உள்நுழை",
        logout: "வெளியேற",
        heroTitle: "விவசாய வருமான மேம்படுத்தல் அமைப்பு",
        heroSubtitle: "இந்திய விவசாயிகளுக்கான AI-இயக்கப்பட்ட பயிர் பரிந்துரைகள் மற்றும் வருமான மேம்படுத்தல்",
        getStarted: "தொடங்க",
        learnMore: "மேலும் அறிக",
        feature1Title: "AI பயிர் பரிந்துரை",
        feature1Desc: "மண் நிலைமைகள், வானிலை தரவு மற்றும் வயல் பகுப்பாய்வின் அடிப்படையில் அறிவார்ந்த பயிர் பரிந்துரைகளைப் பெறுங்கள்",
        feature2Title: "வருமான மேம்படுத்தல்",
        feature2Desc: "தரவு-இயக்கப்பட்ட பயிர் ஒதுக்கீடு மற்றும் பட்ஜெட் மேம்படுத்தலுடன் உங்கள் விவசாய வருமானத்தை அதிகரிக்கவும்",
        feature3Title: "வயல் மேலாண்மை",
        feature3Desc: "விரிவான மண் மற்றும் வானிலை தரவுகளுடன் பல வயல்களைக் கண்காணித்து நிர்வகிக்கவும்",
        feature4Title: "விளைச்சல் கணிப்பு",
        feature4Desc: "நடவு செய்வதற்கு முன் பயிர் விளைச்சல் மற்றும் எதிர்பார்க்கப்படும் வருமானத்தை கணிக்கவும்",
        loginRequired: "இந்த அம்சத்தை அணுக உள்நுழையவும்",
        welcome: "வரவேற்கிறோம்",
        selectLanguage: "உங்கள் மொழியைத் தேர்ந்தெடுக்கவும்",
        languageSaved: "மொழி விருப்பம் சேமிக்கப்பட்டது"
    },
    te: {
        home: "హోమ్",
        cropRecommendation: "పంట సిఫార్సు",
        incomeOptimizer: "ఆదాయ ఆప్టిమైజేషన్",
        myFields: "నా పొలాలు",
        login: "లాగిన్",
        logout: "లాగ్అవుట్",
        heroTitle: "వ్యవసాయ ఆదాయ ఆప్టిమైజేషన్ సిస్టమ్",
        heroSubtitle: "భారతీయ రైతులకు AI-నడిచే పంట సిఫార్సులు మరియు ఆదాయ ఆప్టిమైజేషన్",
        getStarted: "ప్రారంభించండి",
        learnMore: "మరింత తెలుసుకోండి",
        feature1Title: "AI పంట సిఫార్సు",
        feature1Desc: "నేల పరిస్థితులు, వాతావరణ డేటా మరియు పొల విశ్లేషణ ఆధారంగా తెలివైన పంట సిఫార్సులను పొందండి",
        feature2Title: "ఆదాయ ఆప్టిమైజేషన్",
        feature2Desc: "డేటా-నడిచే పంట కేటాయింపు మరియు బడ్జెట్ ఆప్టిమైజేషన్తో మీ వ్యవసాయ ఆదాయాన్ని పెంచండి",
        feature3Title: "పొల నిర్వహణ",
        feature3Desc: "వివరణాత్మక నేల మరియు వాతావరణ డేటాతో అనేక పొలాలను ట్రాక్ చేసి నిర్వహించండి",
        feature4Title: "దిగుబడి అంచనా",
        feature4Desc: "నాటడానికి ముందు పంట దిగుబడి మరియు అంచనా ఆదాయాన్ని అంచనా వేయండి",
        loginRequired: "దయచేసి ఈ ఫీచర్ను యాక్సెస్ చేయడానికి లాగిన్ చేయండి",
        welcome: "స్వాగతం",
        selectLanguage: "మీ భాషను ఎంచుకోండి",
        languageSaved: "భాష ప్రాధాన్యత సేవ్ చేయబడింది"
    },
    kn: {
        home: "ಮುಖಪುಟ",
        cropRecommendation: "ಬೆಳೆ ಶಿಫಾರಸು",
        incomeOptimizer: "ಆದಾಯ ಆಪ್ಟಿಮೈಸೇಷನ್",
        myFields: "ನನ್ನ ಹೊಲಗಳು",
        login: "ಲಾಗಿನ್",
        logout: "ಲಾಗ್ಔಟ್",
        heroTitle: "ಕೃಷಿ ಆದಾಯ ಆಪ್ಟಿಮೈಸೇಷನ್ ಸಿಸ್ಟಮ್",
        heroSubtitle: "ಭಾರತೀಯ ರೈತರಿಗೆ AI-ಚಾಲಿತ ಬೆಳೆ ಶಿಫಾರಸುಗಳು ಮತ್ತು ಆದಾಯ ಆಪ್ಟಿಮೈಸೇಷನ್",
        getStarted: "ಪ್ರಾರಂಭಿಸಿ",
        learnMore: "ಹೆಚ್ಚು ತಿಳಿಯಿರಿ",
        feature1Title: "AI ಬೆಳೆ ಶಿಫಾರಸು",
        feature1Desc: "ಮಣ್ಣಿನ ಪರಿಸ್ಥಿತಿಗಳು, ಹವಾಮಾನ ಡೇಟಾ ಮತ್ತು ಕ್ಷೇತ್ರ ವಿಶ್ಲೇಷಣೆಯ ಆಧಾರದ ಮೇಲೆ ಬುದ್ಧಿವಂತ ಬೆಳೆ ಶಿಫಾರಸುಗಳನ್ನು ಪಡೆಯಿರಿ",
        feature2Title: "ಆದಾಯ ಆಪ್ಟಿಮೈಸೇಷನ್",
        feature2Desc: "ಡೇಟಾ-ಚಾಲಿತ ಬೆಳೆ ಹಂಚಿಕೆ ಮತ್ತು ಬಜೆಟ್ ಆಪ್ಟಿಮೈಸೇಷನ್‌ನೊಂದಿಗೆ ನಿಮ್ಮ ಕೃಷಿ ಆದಾಯವನ್ನು ಹೆಚ್ಚಿಸಿ",
        feature3Title: "ಕ್ಷೇತ್ರ ನಿರ್ವಹಣೆ",
        feature3Desc: "ವಿವರವಾದ ಮಣ್ಣು ಮತ್ತು ಹವಾಮಾನ ಡೇಟಾದೊಂದಿಗೆ ಅನೇಕ ಕ್ಷೇತ್ರಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ ಮತ್ತು ನಿರ್ವಹಿಸಿ",
        feature4Title: "ಉತ್ಪಾದನೆ ಭವಿಷ್ಯ",
        feature4Desc: "ನೆಡುವಿಕೆ ಮಾಡುವ ಮೊದಲು ಬೆಳೆ ಉತ್ಪಾದನೆ ಮತ್ತು ನಿರೀಕ್ಷಿತ ಆದಾಯವನ್ನು ಭವಿಷ್ಯ ನುಡಿಯಿರಿ",
        loginRequired: "ದಯವಿಟ್ಟು ಈ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಪ್ರವೇಶಿಸಲು ಲಾಗಿನ್ ಮಾಡಿ",
        welcome: "ಸ್ವಾಗತ",
        selectLanguage: "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        languageSaved: "ಭಾಷಾ ಆದ್ಯತೆ ಉಳಿಸಲಾಗಿದೆ"
    },
    gu: {
        home: "હોમ",
        cropRecommendation: "પાક ભલામણ",
        incomeOptimizer: "આવક ઓપ્ટિમાઇઝેશન",
        myFields: "મારા ખેતરો",
        login: "લોગિન",
        logout: "લોગઆઉટ",
        heroTitle: "કૃષિ આવક ઓપ્ટિમાઇઝેશન સિસ્ટમ",
        heroSubtitle: "ભારતીય ખેડૂતો માટે AI-સંચાલિત પાક ભલામણો અને આવક ઓપ્ટિમાઇઝેશન",
        getStarted: "શરૂ કરો",
        learnMore: "વધુ જાણો",
        feature1Title: "AI પાક ભલામણ",
        feature1Desc: "માટીની સ્થિતિ, હવામાન ડેટા અને ખેતર વિશ્લેષણના આધારે બુદ્ધિપૂર્વક પાક ભલામણો મેળવો",
        feature2Title: "આવક ઓપ્ટિમાઇઝેશન",
        feature2Desc: "ડેટા-સંચાલિત પાક ફાળવણી અને બજેટ ઓપ્ટિમાઇઝેશન સાથે તમારી કૃષિ આવક વધારો",
        feature3Title: "ખેતર વ્યવસ્થાપન",
        feature3Desc: "વિગતવાર માટી અને હવામાન ડેટા સાથે અનેક ખેતરોને ટ્રેક અને મેનેજ કરો",
        feature4Title: "ઉત્પાદન આગાહી",
        feature4Desc: "લાગવડ કરતા પહેલા પાક ઉત્પાદન અને અપેક્ષિત આવકની આગાહી કરો",
        loginRequired: "કૃપા કરીને આ સુવિધાને ઍક્સેસ કરવા માટે લોગિન કરો",
        welcome: "સ્વાગત છે",
        selectLanguage: "તમારી ભાષા પસંદ કરો",
        languageSaved: "ભાષા પસંદગી સાચવી"
    },
    bn: {
        home: "হোম",
        cropRecommendation: "ফসল সুপারিশ",
        incomeOptimizer: "আয় অপ্টিমাইজেশন",
        myFields: "আমার ক্ষেত",
        login: "লগইন",
        logout: "লগআউট",
        heroTitle: "কৃষি আয় অপ্টিমাইজেশন সিস্টেম",
        heroSubtitle: "ভারতীয় কৃষকদের জন্য AI-চালিত ফসল সুপারিশ এবং আয় অপ্টিমাইজেশন",
        getStarted: "শুরু করুন",
        learnMore: "আরও জানুন",
        feature1Title: "AI ফসল সুপারিশ",
        feature1Desc: "মাটির অবস্থা, আবহাওয়ার ডেটা এবং ক্ষেত্র বিশ্লেষণের ভিত্তিতে বুদ্ধিমান ফসল সুপারিশ পান",
        feature2Title: "আয় অপ্টিমাইজেশন",
        feature2Desc: "ডেটা-চালিত ফসল বরাদ্দ এবং বাজেট অপ্টিমাইজেশন দিয়ে আপনার কৃষি আয় সর্বাধিক করুন",
        feature3Title: "ক্ষেত্র ব্যবস্থাপনা",
        feature3Desc: "বিস্তারিত মাটি এবং আবহাওয়ার ডেটা সহ একাধিক ক্ষেত্র ট্র্যাক এবং পরিচালনা করুন",
        feature4Title: "ফসল পূর্বাভাস",
        feature4Desc: "রোপণের আগে ফসল ফলন এবং প্রত্যাশিত আয় পূর্বাভাস করুন",
        loginRequired: "এই বৈশিষ্ট্যটি অ্যাক্সেস করতে দয়া করে লগইন করুন",
        welcome: "স্বাগতম",
        selectLanguage: "আপনার ভাষা নির্বাচন করুন",
        languageSaved: "ভাষা পছন্দ সংরক্ষিত হয়েছে"
    },
    ml: {
        home: "ഹോം",
        cropRecommendation: "വിള ശുപാർശ",
        incomeOptimizer: "വരുമാന ഓപ്റ്റിമൈസേഷൻ",
        myFields: "എന്റെ വയലുകൾ",
        login: "ലോഗിൻ",
        logout: "ലോഗൗട്ട്",
        heroTitle: "കൃഷി വരുമാന ഓപ്റ്റിമൈസേഷൻ സിസ്റ്റം",
        heroSubtitle: "ഇന്ത്യൻ കർഷകർക്കായി AI-നിയന്ത്രിത വിള ശുപാർശകളും വരുമാന ഓപ്റ്റിമൈസേഷനും",
        getStarted: "ആരംഭിക്കുക",
        learnMore: "കൂടുതൽ അറിയുക",
        feature1Title: "AI വിള ശുപാർശ",
        feature1Desc: "മണ്ണിന്റെ അവസ്ഥ, കാലാവസ്ഥ ഡാറ്റ, ഫീൽഡ് വിശകലനം എന്നിവയെ അടിസ്ഥാനമാക്കി ബുദ്ധിപരമായ വിള ശുപാർശകൾ നേടുക",
        feature2Title: "വരുമാന ഓപ്റ്റിമൈസേഷൻ",
        feature2Desc: "ഡാറ്റ-നിയന്ത്രിത വിള ഓഹരി, ബജറ്റ് ഓപ്റ്റിമൈസേഷൻ എന്നിവ ഉപയോഗിച്ച് നിങ്ങളുടെ കൃഷി വരുമാനം പരമാവധി ആക്കുക",
        feature3Title: "ഫീൽഡ് മാനേജ്മെന്റ്",
        feature3Desc: "വിശദമായ മണ്ണ്, കാലാവസ്ഥ ഡാറ്റ എന്നിവ ഉപയോഗിച്ച് ഒന്നിലധികം വയലുകൾ ട്രാക്ക് ചെയ്ത് മാനേജ് ചെയ്യുക",
        feature4Title: "വിളവ് പ്രവചനം",
        feature4Desc: "നടുന്നതിന് മുമ്പ് വിളവും പ്രതീക്ഷിക്കുന്ന വരുമാനവും പ്രവചിക്കുക",
        loginRequired: "ഈ ഫീച്ചർ ആക്സസ് ചെയ്യാൻ ദയവായി ലോഗിൻ ചെയ്യുക",
        welcome: "സ്വാഗതം",
        selectLanguage: "നിങ്ങളുടെ ഭാഷ തിരഞ്ഞെടുക്കുക",
        languageSaved: "ഭാഷാ പ്രാധാന്യം സംരക്ഷിച്ചു"
    },
    or: {
        home: "ଘର",
        cropRecommendation: "ଫସଲ ସୁପାରିଶ",
        incomeOptimizer: "ଆୟ ଅପ୍ଟିମାଇଜେସନ୍",
        myFields: "ମୋର କ୍ଷେତ୍ର",
        login: "ଲଗଇନ୍",
        logout: "ଲଗଆଉଟ୍",
        heroTitle: "କୃଷି ଆୟ ଅପ୍ଟିମାଇଜେସନ୍ ସିଷ୍ଟମ୍",
        heroSubtitle: "ଭାରତୀୟ କୃଷକମାନଙ୍କ ପାଇଁ AI-ଚାଳିତ ଫସଲ ସୁପାରିଶ ଏବଂ ଆୟ ଅପ୍ଟିମାଇଜେସନ୍",
        getStarted: "ଆରମ୍ଭ କରନ୍ତୁ",
        learnMore: "ଅଧିକ ଜାଣନ୍ତୁ",
        feature1Title: "AI ଫସଲ ସୁପାରିଶ",
        feature1Desc: "ମାଟିର ସ୍ଥିତି, ପାଣିପାଗ ତଥ୍ୟ ଏବଂ କ୍ଷେତ୍ର ବିଶ୍ଳେଷଣ ଉପରେ ଆଧାର କରି ବୁଦ୍ଧିମାନ ଫସଲ ସୁପାରିଶ ପ୍ରାପ୍ତ କରନ୍ତୁ",
        feature2Title: "ଆୟ ଅପ୍ଟିମାଇଜେସନ୍",
        feature2Desc: "ତଥ୍ୟ-ଚାଳିତ ଫସଲ ବଣ୍ଟନ ଏବଂ ବଜେଟ୍ ଅପ୍ଟିମାଇଜେସନ୍ ସହିତ ଆପଣଙ୍କର କୃଷି ଆୟକୁ ସର୍ବାଧିକ କରନ୍ତୁ",
        feature3Title: "କ୍ଷେତ୍ର ପରିଚାଳନା",
        feature3Desc: "ବିସ୍ତୃତ ମାଟି ଏବଂ ପାଣିପାଗ ତଥ୍ୟ ସହିତ ଅନେକ କ୍ଷେତ୍ରକୁ ଟ୍ରାକ୍ ଏବଂ ପରିଚାଳନା କରନ୍ତୁ",
        feature4Title: "ଫସଲ ପୂର୍ବାନୁମାନ",
        feature4Desc: "ରୋପଣ କରିବା ପୂର୍ବରୁ ଫସଲ ଫସଲ ଏବଂ ଆଶା କରାଯାଉଥିବା ଆୟକୁ ପୂର୍ବାନୁମାନ କରନ୍ତୁ",
        loginRequired: "ଦୟାକରି ଏହି ବିଶେଷତା ପ୍ରବେଶ କରିବାକୁ ଲଗଇନ୍ କରନ୍ତୁ",
        welcome: "ସ୍ୱାଗତ",
        selectLanguage: "ଆପଣଙ୍କର ଭାଷା ବାଛନ୍ତୁ",
        languageSaved: "ଭାଷା ପସନ୍ଦ ସଞ୍ଚିତ ହେଲା"
    },
    pa: {
        home: "ਘਰ",
        cropRecommendation: "ਫਸਲ ਸਿਫਾਰਸ਼",
        incomeOptimizer: "ਆਮਦਨੀ ਆਪਟੀਮਾਈਜੇਸ਼ਨ",
        myFields: "ਮੇਰੇ ਖੇਤ",
        login: "ਲਾਗਇਨ",
        logout: "ਲਾਗਆਉਟ",
        heroTitle: "ਖੇਤੀਬਾੜੀ ਆਮਦਨੀ ਆਪਟੀਮਾਈਜੇਸ਼ਨ ਸਿਸਟਮ",
        heroSubtitle: "ਭਾਰਤੀ ਕਿਸਾਨਾਂ ਲਈ AI-ਸੰਚਾਲਿਤ ਫਸਲ ਸਿਫਾਰਸ਼ਾਂ ਅਤੇ ਆਮਦਨੀ ਆਪਟੀਮਾਈਜੇਸ਼ਨ",
        getStarted: "ਸ਼ੁਰੂ ਕਰੋ",
        learnMore: "ਹੋਰ ਜਾਣੋ",
        feature1Title: "AI ਫਸਲ ਸਿਫਾਰਸ਼",
        feature1Desc: "ਮਿੱਟੀ ਦੀਆਂ ਹਾਲਤਾਂ, ਮੌਸਮ ਡੇਟਾ ਅਤੇ ਖੇਤ ਵਿਸ਼ਲੇਸ਼ਣ ਦੇ ਆਧਾਰ 'ਤੇ ਬੁੱਧੀਵਾਨ ਫਸਲ ਸਿਫਾਰਸ਼ਾਂ ਪ੍ਰਾਪਤ ਕਰੋ",
        feature2Title: "ਆਮਦਨੀ ਆਪਟੀਮਾਈਜੇਸ਼ਨ",
        feature2Desc: "ਡੇਟਾ-ਸੰਚਾਲਿਤ ਫਸਲ ਆਵੰਟਨ ਅਤੇ ਬਜਟ ਆਪਟੀਮਾਈਜੇਸ਼ਨ ਨਾਲ ਆਪਣੀ ਖੇਤੀਬਾੜੀ ਆਮਦਨੀ ਨੂੰ ਵੱਧ ਤੋਂ ਵੱਧ ਕਰੋ",
        feature3Title: "ਖੇਤ ਪ੍ਰਬੰਧਨ",
        feature3Desc: "ਵਿਸਤ੍ਰਿਤ ਮਿੱਟੀ ਅਤੇ ਮੌਸਮ ਡੇਟਾ ਦੇ ਨਾਲ ਕਈ ਖੇਤਾਂ ਨੂੰ ਟਰੈਕ ਅਤੇ ਪ੍ਰਬੰਧਨ ਕਰੋ",
        feature4Title: "ਫਸਲ ਪੂਰਵਾਨੁਮਾਨ",
        feature4Desc: "ਬੀਜਣ ਤੋਂ ਪਹਿਲਾਂ ਫਸਲ ਉਪਜ ਅਤੇ ਉਮੀਦਵਾਰ ਆਮਦਨੀ ਦਾ ਅਨੁਮਾਨ ਲਗਾਓ",
        loginRequired: "ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਵਿਸ਼ੇਸ਼ਤਾ ਤੱਕ ਪਹੁੰਚਣ ਲਈ ਲਾਗਇਨ ਕਰੋ",
        welcome: "ਜੀ ਆਇਆਂ ਨੂੰ",
        selectLanguage: "ਆਪਣੀ ਭਾਸ਼ਾ ਚੁਣੋ",
        languageSaved: "ਭਾਸ਼ਾ ਤਰਜੀਹ ਸੁਰੱਖਿਅਤ ਕੀਤੀ ਗਈ"
    }
};

// Language management
class LanguageManager {
    constructor() {
        this.currentLang = localStorage.getItem('selectedLanguage') || 'en';
        this.init();
    }
    
    init() {
        // Check if language is already selected
        const langSelected = localStorage.getItem('languageSelected');
        if (!langSelected) {
            // Show language selection popup on first visit
            setTimeout(() => this.showLanguagePopup(), 500);
        }
        
        this.applyLanguage(this.currentLang);
    }
    
    showLanguagePopup() {
        const popup = document.createElement('div');
        popup.id = 'languagePopup';
        popup.className = 'language-popup-overlay';
        popup.innerHTML = `
            <div class="language-popup">
                <div class="language-popup-header">
                    <h2>🌐 Select Your Language / अपनी भाषा चुनें</h2>
                    <p>Choose your preferred language to continue</p>
                </div>
                <div class="language-grid">
                    <button class="language-option" data-lang="en">
                        <span class="flag">🇬🇧</span>
                        <span class="lang-name">English</span>
                    </button>
                    <button class="language-option" data-lang="hi">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">हिंदी (Hindi)</span>
                    </button>
                    <button class="language-option" data-lang="mr">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">मराठी (Marathi)</span>
                    </button>
                    <button class="language-option" data-lang="ta">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">தமிழ் (Tamil)</span>
                    </button>
                    <button class="language-option" data-lang="te">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">తెలుగు (Telugu)</span>
                    </button>
                    <button class="language-option" data-lang="kn">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">ಕನ್ನಡ (Kannada)</span>
                    </button>
                    <button class="language-option" data-lang="gu">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">ગુજરાતી (Gujarati)</span>
                    </button>
                    <button class="language-option" data-lang="bn">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">বাংলা (Bengali)</span>
                    </button>
                    <button class="language-option" data-lang="ml">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">മലയാളം (Malayalam)</span>
                    </button>
                    <button class="language-option" data-lang="or">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">ଓଡ଼ିଆ (Odia)</span>
                    </button>
                    <button class="language-option" data-lang="pa">
                        <span class="flag">🇮🇳</span>
                        <span class="lang-name">ਪੰਜਾਬੀ (Punjabi)</span>
                    </button>
                </div>
                <button class="btn btn-primary btn-block" id="confirmLanguage" style="display: none;">
                    Continue / जारी रखें
                </button>
            </div>
        `;
        
        document.body.appendChild(popup);
        
        // Language selection
        const options = popup.querySelectorAll('.language-option');
        const confirmBtn = popup.querySelector('#confirmLanguage');
        let selectedLang = this.currentLang;
        
        options.forEach(option => {
            option.addEventListener('click', () => {
                options.forEach(opt => opt.classList.remove('selected'));
                option.classList.add('selected');
                selectedLang = option.dataset.lang;
                confirmBtn.style.display = 'block';
            });
        });
        
        // Confirm selection
        confirmBtn.addEventListener('click', () => {
            this.setLanguage(selectedLang);
            popup.remove();
            if (typeof showToast === 'function') {
                showToast('Language preference saved', 'success');
            }
        });
    }
    
    setLanguage(lang) {
        this.currentLang = lang;
        localStorage.setItem('selectedLanguage', lang);
        localStorage.setItem('languageSelected', 'true');
        this.applyLanguage(lang);
    }
    
    applyLanguage(lang) {
        const t = translations[lang] || translations.en;
        
        // Update all elements with data-i18n attribute
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const key = el.getAttribute('data-i18n');
            if (t[key]) {
                el.textContent = t[key];
            }
        });
        
        // Update page title
        if (t.heroTitle) {
            document.title = t.heroTitle + ' - AgriOptimize';
        }
    }
    
    t(key) {
        return translations[this.currentLang]?.[key] || translations.en[key] || key;
    }
}

// Global language manager
const langManager = new LanguageManager();

// Export for use in other files
window.langManager = langManager;
window.t = (key) => langManager.t(key);

