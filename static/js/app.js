// Global variables
let selectedFile = null;
let currentLanguage = 'en';
let indianStates = [];

// Complete UI text translations
const uiText = {
    en: {
        uploadTitle: "Upload Plant Image",
        uploadSubtitle: "Take a photo of the affected plant leaf or upload an existing image",
        analyzeText: "Analyze Image",
        analyzeAnotherText: "Analyze Another Plant",
        loadingText: "Analyzing image...",
        loadingSubtext: "Please wait while we detect the disease",
        descTitle: "Description",
        causesTitle: "Causes",
        treatmentTitle: "Treatment",
        preventionTitle: "Prevention",
        organicTitle: "Organic Solutions",
        tipsTitle: "Disease Prevention Tips",
        result: "Result",
        plant: "Plant",
        confidence: "Confidence",
        selectState: "Select State",
        chooseImage: "Choose Image",
        captureImage: "Capture Image",
        weatherTitle: "Weather",
        temp: "Temp",
        humidity: "Humidity"
    },
    hi: {
        uploadTitle: "पौधे की छवि अपलोड करें",
        uploadSubtitle: "प्रभावित पौधे की पत्ती की फोटो लें या मौजूदा छवि अपलोड करें",
        analyzeText: "छवि का विश्लेषण करें",
        analyzeAnotherText: "दूसरा पौधा जांचें",
        loadingText: "छवि का विश्लेषण हो रहा है...",
        loadingSubtext: "कृपया प्रतीक्षा करें जब हम रोग का पता लगाते हैं",
        descTitle: "विवरण",
        causesTitle: "कारण",
        treatmentTitle: "उपचार",
        preventionTitle: "रोकथाम",
        organicTitle: "जैविक समाधान",
        tipsTitle: "रोग रोकथाम के सुझाव",
        result: "परिणाम",
        plant: "फसल",
        confidence: "विश्वास स्तर",
        selectState: "राज्य चुनें",
        chooseImage: "छवि चुनें",
        captureImage: "फोटो लें",
        weatherTitle: "मौसम",
        temp: "तापमान",
        humidity: "नमी"
    },
    ta: {
        uploadTitle: "தாவர படத்தை பதிவேற்றவும்",
        uploadSubtitle: "பாதிக்கப்பட்ட தாவர இலையின் புகைப்படம் எடுக்கவும் அல்லது ஏற்கனவே உள்ள படத்தை பதிவேற்றவும்",
        analyzeText: "படத்தை பகுப்பாய்வு செய்யவும்",
        analyzeAnotherText: "மற்றொரு தாவரத்தை பரிசோதிக்கவும்",
        loadingText: "படத்தை பகுப்பாய்வு செய்கிறது...",
        loadingSubtext: "நோயைக் கண்டறியும் போது காத்திருக்கவும்",
        descTitle: "விளக்கம்",
        causesTitle: "காரணங்கள்",
        treatmentTitle: "சிகிச்சை",
        preventionTitle: "தடுப்பு",
        organicTitle: "இயற்கை தீர்வுகள்",
        tipsTitle: "நோய் தடுப்பு குறிப்புகள்",
        result: "முடிவு",
        plant: "தாவரம்",
        confidence: "நம்பிக்கை நிலை",
        selectState: "மாநிலத்தைத் தேர்ந்தெடுக்கவும்",
        chooseImage: "படத்தைத் தேர்ந்தெடுக்கவும்",
        captureImage: "புகைப்படம் எடுக்கவும்",
        weatherTitle: "வானிலை",
        temp: "வெப்பநிலை",
        humidity: "ஈரப்பதம்"
    },
    ml: {
        uploadTitle: "ചെടിയുടെ ചിത്രം അപ്‌ലോഡ് ചെയ്യുക",
        uploadSubtitle: "ബാധിച്ച ചെടിയുടെ ഇലയുടെ ഫോട്ടോ എടുക്കുക അല്ലെങ്കിൽ നിലവിലുള്ള ചിത്രം അപ്‌ലോഡ് ചെയ്യുക",
        analyzeText: "ചിത്രം വിശകലനം ചെയ്യുക",
        analyzeAnotherText: "മറ്റൊരു ചെടി പരിശോധിക്കുക",
        loadingText: "ചിത്രം വിശകലനം ചെയ്യുന്നു...",
        loadingSubtext: "രോഗം കണ്ടെത്തുമ്പോൾ കാത്തിരിക്കുക",
        descTitle: "വിവരണം",
        causesTitle: "കാരണങ്ങൾ",
        treatmentTitle: "ചികിത്സ",
        preventionTitle: "പ്രതിരോധം",
        organicTitle: "ജൈവ പരിഹാരങ്ങൾ",
        tipsTitle: "രോഗ പ്രതിരോധ നുറുങ്ങുകൾ",
        result: "ഫലം",
        plant: "ചെടി",
        confidence: "ആത്മവിശ്വാസ നില",
        selectState: "സംസ്ഥാനം തിരഞ്ഞെടുക്കുക",
        chooseImage: "ചിത്രം തിരഞ്ഞെടുക്കുക",
        captureImage: "ഫോട്ടോ എടുക്കുക",
        weatherTitle: "കാലാവസ്ഥ",
        temp: "താപനില",
        humidity: "ആർദ്രത"
    }
};

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Load Indian states
    loadIndianStates();
    
    // Load prevention tips
    loadPreventionTips();
    
    // Language change handler
    document.getElementById('language').addEventListener('change', function(e) {
        currentLanguage = e.target.value;
        updateUILanguage();
    });
    
    // State change handler
    document.getElementById('stateSelector').addEventListener('change', function(e) {
        console.log('State changed to:', e.target.value);
    });
    
    // File input handler
    document.getElementById('fileInput').addEventListener('change', function(e) {
        if (e.target.files && e.target.files[0]) {
            selectedFile = e.target.files[0];
            displayPreview(selectedFile);
        }
    });
});

// Load Indian states from server
async function loadIndianStates() {
    try {
        const response = await fetch('/get-states');
        const data = await response.json();
        
        if (data.success) {
            indianStates = data.states;
            const stateSelector = document.getElementById('stateSelector');
            
            // Clear existing options
            stateSelector.innerHTML = '';
            
            // Add states
            indianStates.forEach(state => {
                const option = document.createElement('option');
                option.value = state;
                option.textContent = state;
                stateSelector.appendChild(option);
            });
            
            // Set default to Tamil Nadu
            stateSelector.value = 'Tamil Nadu';
        }
    } catch (error) {
        console.error('Error loading states:', error);
    }
}

// Update all UI text based on selected language
function updateUILanguage() {
    const text = uiText[currentLanguage];
    
    // Update all text elements
    const elements = {
        'uploadTitle': text.uploadTitle,
        'uploadSubtitle': text.uploadSubtitle,
        'analyzeText': text.analyzeText,
        'analyzeAnotherText': text.analyzeAnotherText,
        'loadingText': text.loadingText,
        'loadingSubtext': text.loadingSubtext,
        'descTitle': text.descTitle,
        'causesTitle': text.causesTitle,
        'treatmentTitle': text.treatmentTitle,
        'preventionTitle': text.preventionTitle,
        'organicTitle': text.organicTitle,
        'tipsTitle': text.tipsTitle,
        'stateSelectorLabel': text.selectState
    };
    
    // Update each element
    for (const [id, value] of Object.entries(elements)) {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = value;
        }
    }
    
    // Update button labels
    document.querySelector('label[for="fileInput"] span:last-child').textContent = text.chooseImage;
    document.querySelector('.btn-secondary span:last-child').textContent = text.captureImage;
    
    // Reload prevention tips in new language
    loadPreventionTips();
}

// Capture image from camera
function captureImage() {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = 'image/*';
    input.capture = 'environment';
    input.onchange = function(e) {
        if (e.target.files && e.target.files[0]) {
            selectedFile = e.target.files[0];
            displayPreview(selectedFile);
        }
    };
    input.click();
}

// Display image preview
function displayPreview(file) {
    const reader = new FileReader();
    reader.onload = function(e) {
        document.getElementById('previewImage').src = e.target.result;
        document.getElementById('previewSection').style.display = 'block';
        document.getElementById('resultsSection').style.display = 'none';
        document.getElementById('errorMessage').style.display = 'none';
        
        // Scroll to preview
        document.getElementById('previewSection').scrollIntoView({ 
            behavior: 'smooth', 
            block: 'nearest' 
        });
    };
    reader.readAsDataURL(file);
}

// Analyze image
async function analyzeImage() {
    if (!selectedFile) {
        showError('Please select an image first');
        return;
    }

    // Show loading
    document.getElementById('loading').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorMessage').style.display = 'none';
    document.getElementById('previewSection').style.display = 'none';

    // Get selected state
    const selectedState = document.getElementById('stateSelector').value;

    // Prepare form data
    const formData = new FormData();
    formData.append('file', selectedFile);
    formData.append('language', currentLanguage);
    formData.append('state', selectedState);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'Analysis failed');
        }
    } catch (error) {
        showError('Network error: ' + error.message);
    } finally {
        document.getElementById('loading').style.display = 'none';
    }
}

// Display results with proper translation
function displayResults(data) {
    const text = uiText[currentLanguage];
    
    // Check if healthy
    const isHealthy = data.prediction.disease.toLowerCase().includes('healthy') || 
                     data.prediction.disease.toLowerCase().includes('स्वस्थ') ||
                     data.prediction.disease.toLowerCase().includes('ஆரோக்கியமான') ||
                     data.prediction.disease.toLowerCase().includes('ആരോഗ്യകരമായ');
    
    // Update alert box
    const alertBox = document.getElementById('alertBox');
    if (isHealthy) {
        alertBox.className = 'alert-box alert-success';
        alertBox.querySelector('.alert-icon').textContent = '✅';
    } else {
        alertBox.className = 'alert-box alert-warning';
        alertBox.querySelector('.alert-icon').textContent = '⚠️';
    }
    
    // Update prediction info
    document.getElementById('alertTitle').textContent = text.result;
    document.getElementById('plantType').textContent = `${text.plant}: ${data.prediction.plant}`;
    document.getElementById('diseaseName').textContent = data.prediction.disease;
    document.getElementById('confidence').textContent = `${text.confidence}: ${data.prediction.confidence}%`;

    // Update weather info
    if (data.weather) {
        document.getElementById('weatherLocation').textContent = data.weather.state;
        document.getElementById('temperature').textContent = data.weather.temperature;
        document.getElementById('humidity').textContent = data.weather.humidity;
    }

    // Get disease info
    const info = data.disease_info;
    
    // Update symptoms
    document.getElementById('symptoms').textContent = info.symptoms || '-';
    
    // Update causes
    document.getElementById('causes').textContent = info.causes || '-';
    
    // Update treatment list
    const treatmentList = document.getElementById('treatmentList');
    treatmentList.innerHTML = '';
    const treatments = info.treatment || info.immediate_actions || [];
    
    if (treatments.length > 0) {
        treatments.forEach((item, index) => {
            const li = document.createElement('li');
            li.innerHTML = `
                <span class="list-number">${index + 1}</span>
                <span>${item}</span>
            `;
            treatmentList.appendChild(li);
        });
    } else {
        treatmentList.innerHTML = '<li>No treatment information available</li>';
    }
    
    // Update prevention list
    const preventionList = document.getElementById('preventionList');
    preventionList.innerHTML = '';
    const preventions = info.prevention || [];
    
    if (preventions.length > 0) {
        preventions.forEach((item, index) => {
            const li = document.createElement('li');
            li.innerHTML = `
                <span class="list-number">${index + 1}</span>
                <span>${item}</span>
            `;
            preventionList.appendChild(li);
        });
    } else {
        preventionList.innerHTML = '<li>No prevention information available</li>';
    }
    
    // Update organic solutions list
    const organicList = document.getElementById('organicList');
    organicList.innerHTML = '';
    const organics = info.organic_solutions || info.care_tips || [];
    
    if (organics.length > 0) {
        organics.forEach((item, index) => {
            const li = document.createElement('li');
            li.innerHTML = `
                <span class="list-number">${index + 1}</span>
                <span>${item}</span>
            `;
            organicList.appendChild(li);
        });
    } else {
        organicList.innerHTML = '<li>No organic solutions available</li>';
    }

    // Show results section
    document.getElementById('resultsSection').style.display = 'block';
    
    // Scroll to results
    setTimeout(() => {
        document.getElementById('resultsSection').scrollIntoView({ 
            behavior: 'smooth', 
            block: 'start' 
        });
    }, 100);
}

// Load prevention tips with translation
async function loadPreventionTips() {
    try {
        const response = await fetch(`/prevention-tips?language=${currentLanguage}`);
        const result = await response.json();
        
        if (result.success) {
            const tipsGrid = document.getElementById('tipsGrid');
            tipsGrid.innerHTML = '';
            
            result.data.tips.forEach(tip => {
                const tipCard = document.createElement('div');
                tipCard.className = 'tip-card';
                tipCard.innerHTML = `
                    <div class="tip-icon">${tip.icon}</div>
                    <div class="tip-title">${tip.title}</div>
                    <div class="tip-description">${tip.description}</div>
                `;
                tipsGrid.appendChild(tipCard);
            });
        }
    } catch (error) {
        console.error('Error loading prevention tips:', error);
    }
}

// Show error message
function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    errorDiv.textContent = '❌ ' + message;
    errorDiv.style.display = 'block';
    
    // Scroll to error
    errorDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    
    // Hide after 5 seconds
    setTimeout(() => {
        errorDiv.style.display = 'none';
    }, 5000);
}

// Reset form
function resetForm() {
    selectedFile = null;
    document.getElementById('fileInput').value = '';
    document.getElementById('previewSection').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorMessage').style.display = 'none';
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}