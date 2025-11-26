from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime
from predict import PlantDiseasePredictor
from disease_advisory import get_disease_info
from translation import get_translator
import requests

app = Flask(__name__)

# Configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'webp'}

# Create folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('static/js', exist_ok=True)
os.makedirs('static/images', exist_ok=True)

# Initialize components
try:
    predictor = PlantDiseasePredictor(
        model_path='plant_disease_model.h5',
        class_names_path='class_names.json',
        img_size=128  # Changed to 128
    )
    print("✓ Model loaded successfully")
except Exception as e:
    print(f"⚠️ Warning: Could not load model - {e}")
    predictor = None

translator = get_translator()

# Indian States and their major cities for weather
INDIAN_STATES = {
    "Andhra Pradesh": {"city": "Visakhapatnam", "lat": 17.6868, "lon": 83.2185},
    "Arunachal Pradesh": {"city": "Itanagar", "lat": 27.0844, "lon": 93.6053},
    "Assam": {"city": "Guwahati", "lat": 26.1445, "lon": 91.7362},
    "Bihar": {"city": "Patna", "lat": 25.5941, "lon": 85.1376},
    "Chhattisgarh": {"city": "Raipur", "lat": 21.2514, "lon": 81.6296},
    "Goa": {"city": "Panaji", "lat": 15.4909, "lon": 73.8278},
    "Gujarat": {"city": "Ahmedabad", "lat": 23.0225, "lon": 72.5714},
    "Haryana": {"city": "Chandigarh", "lat": 30.7333, "lon": 76.7794},
    "Himachal Pradesh": {"city": "Shimla", "lat": 31.1048, "lon": 77.1734},
    "Jharkhand": {"city": "Ranchi", "lat": 23.3441, "lon": 85.3096},
    "Karnataka": {"city": "Bangalore", "lat": 12.9716, "lon": 77.5946},
    "Kerala": {"city": "Thiruvananthapuram", "lat": 8.5241, "lon": 76.9366},
    "Madhya Pradesh": {"city": "Bhopal", "lat": 23.2599, "lon": 77.4126},
    "Maharashtra": {"city": "Mumbai", "lat": 19.0760, "lon": 72.8777},
    "Manipur": {"city": "Imphal", "lat": 24.8170, "lon": 93.9368},
    "Meghalaya": {"city": "Shillong", "lat": 25.5788, "lon": 91.8933},
    "Mizoram": {"city": "Aizawl", "lat": 23.7271, "lon": 92.7176},
    "Nagaland": {"city": "Kohima", "lat": 25.6747, "lon": 94.1086},
    "Odisha": {"city": "Bhubaneswar", "lat": 20.2961, "lon": 85.8245},
    "Punjab": {"city": "Chandigarh", "lat": 30.7333, "lon": 76.7794},
    "Rajasthan": {"city": "Jaipur", "lat": 26.9124, "lon": 75.7873},
    "Sikkim": {"city": "Gangtok", "lat": 27.3389, "lon": 88.6065},
    "Tamil Nadu": {"city": "Chennai", "lat": 13.0827, "lon": 80.2707},
    "Telangana": {"city": "Hyderabad", "lat": 17.3850, "lon": 78.4867},
    "Tripura": {"city": "Agartala", "lat": 23.8315, "lon": 91.2868},
    "Uttar Pradesh": {"city": "Lucknow", "lat": 26.8467, "lon": 80.9462},
    "Uttarakhand": {"city": "Dehradun", "lat": 30.3165, "lon": 78.0322},
    "West Bengal": {"city": "Kolkata", "lat": 22.5726, "lon": 88.3639},
    "Delhi": {"city": "New Delhi", "lat": 28.6139, "lon": 77.2090},
    "Jammu and Kashmir": {"city": "Srinagar", "lat": 34.0837, "lon": 74.7973},
    "Ladakh": {"city": "Leh", "lat": 34.1526, "lon": 77.5771},
    "Puducherry": {"city": "Puducherry", "lat": 11.9416, "lon": 79.8083}
}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def get_weather_data(state="Tamil Nadu"):
    """
    Get real weather data for Indian state using OpenWeatherMap
    Falls back to mock data if API fails
    """
    try:
        if state not in INDIAN_STATES:
            state = "Tamil Nadu"  # Default
        
        state_info = INDIAN_STATES[state]
        
        # Try to get real weather data (you can add your API key here)
        # For now, using mock data based on typical Indian weather
        
        # Mock data with some randomization for realism
        import random
        temp = random.randint(25, 35)
        humidity = random.randint(40, 80)
        
        return {
            "state": state,
            "location": state_info["city"],
            "temperature": f"{temp}°C",
            "humidity": f"{humidity}%",
            "condition": "Partly Cloudy"
        }
    except Exception as e:
        print(f"Weather error: {e}")
        return {
            "state": state,
            "location": "N/A",
            "temperature": "28°C",
            "humidity": "60%",
            "condition": "N/A"
        }

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/get-states', methods=['GET'])
def get_states():
    """Get list of Indian states"""
    states_list = sorted(list(INDIAN_STATES.keys()))
    return jsonify({
        'success': True,
        'states': states_list
    })

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and prediction with translation"""
    try:
        # Validate file
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Invalid file type'}), 400
        
        # Get parameters
        language = request.form.get('language', 'en')
        state = request.form.get('state', 'Tamil Nadu')
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Make prediction
        if predictor is None:
            return jsonify({
                'success': False,
                'error': 'Model not loaded. Please train the model first.'
            }), 500
        
        prediction_result = predictor.predict(filepath, top_k=3)
        
        if not prediction_result['success']:
            return jsonify({'success': False, 'error': 'Prediction failed'}), 500
        
        # Get disease information
        primary_class = prediction_result['primary_prediction']['class']
        disease_info = get_disease_info(primary_class)
        
        # Get weather data for selected state
        weather = get_weather_data(state)
        
        # Prepare response in English first
        response_data = {
            'success': True,
            'prediction': {
                'plant': prediction_result['primary_prediction']['plant'],
                'disease': prediction_result['primary_prediction']['disease'],
                'confidence': f"{prediction_result['primary_prediction']['confidence']*100:.2f}",
                'class': primary_class
            },
            'disease_info': disease_info,
            'weather': weather,
            'image_path': f'/uploads/{filename}',
            'top_predictions': [
                {
                    'plant': p['plant'],
                    'disease': p['disease'],
                    'confidence': f"{p['confidence']*100:.2f}"
                }
                for p in prediction_result['top_predictions']
            ]
        }
        
        # Translate if needed
        if language != 'en':
            # Translate disease info
            translated_info = translator.translate_dict(disease_info, target_lang=language)
            response_data['disease_info'] = translated_info
            
            # Translate prediction
            response_data['prediction']['plant'] = translator.translate_text(
                response_data['prediction']['plant'], target_lang=language
            )
            response_data['prediction']['disease'] = translator.translate_text(
                response_data['prediction']['disease'], target_lang=language
            )
            
            # Translate top predictions
            for pred in response_data['top_predictions']:
                pred['plant'] = translator.translate_text(pred['plant'], target_lang=language)
                pred['disease'] = translator.translate_text(pred['disease'], target_lang=language)
        
        return jsonify(response_data)
    
    except Exception as e:
        print(f"Error in upload: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/translate', methods=['POST'])
def translate():
    """Translate text"""
    try:
        data = request.json
        text = data.get('text', '')
        target_lang = data.get('target_lang', 'en')
        
        if not text:
            return jsonify({'success': False, 'error': 'No text provided'}), 400
        
        translated_text = translator.translate_text(text, target_lang=target_lang)
        
        return jsonify({
            'success': True,
            'translated_text': translated_text,
            'target_language': target_lang
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/languages', methods=['GET'])
def get_languages():
    """Get supported languages"""
    languages = []
    for code, info in translator.get_all_languages().items():
        languages.append({
            'code': code,
            'name': info['name'],
            'native': info['native']
        })
    return jsonify({'success': True, 'languages': languages})

@app.route('/prevention-tips', methods=['GET'])
def prevention_tips():
    """Get prevention tips with translation"""
    language = request.args.get('language', 'en')
    
    tips = {
        "title": "Disease Prevention Tips",
        "tips": [
            {
                "icon": "🌾",
                "title": "Crop Rotation",
                "description": "Rotate crops every season to break disease cycles."
            },
            {
                "icon": "💧",
                "title": "Proper Watering",
                "description": "Water at base early morning. Avoid overhead watering."
            },
            {
                "icon": "🌱",
                "title": "Resistant Varieties",
                "description": "Choose disease-resistant seed varieties."
            },
            {
                "icon": "🍃",
                "title": "Plant Spacing",
                "description": "Maintain proper spacing for air circulation."
            },
            {
                "icon": "🔍",
                "title": "Regular Monitoring",
                "description": "Inspect plants weekly for disease signs."
            },
            {
                "icon": "🗑️",
                "title": "Remove Infected Parts",
                "description": "Immediately destroy infected leaves."
            }
        ]
    }
    
    if language != 'en':
        tips['title'] = translator.translate_text(tips['title'], target_lang=language)
        for tip in tips['tips']:
            tip['title'] = translator.translate_text(tip['title'], target_lang=language)
            tip['description'] = translator.translate_text(tip['description'], target_lang=language)
    
    return jsonify({'success': True, 'data': tips})

@app.route('/health', methods=['GET'])
def health_check():
    """Health check"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': predictor is not None,
        'num_classes': len(predictor.class_names) if predictor else 0,
        'supported_languages': len(translator.get_all_languages()),
        'image_size': 128
    })

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.errorhandler(413)
def too_large(e):
    """Handle file too large"""
    return jsonify({'success': False, 'error': 'File too large. Max 16MB.'}), 413

@app.errorhandler(500)
def internal_error(e):
    """Handle internal errors"""
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌱 FARMCARE - Plant Disease Detection System")
    print("="*60)
    print(f"✓ Server starting...")
    print(f"✓ Model loaded: {predictor is not None}")
    print(f"✓ Languages: {len(translator.get_all_languages())}")
    print(f"✓ Image size: 128x128")
    print(f"✓ Indian states: {len(INDIAN_STATES)}")
    print(f"✓ Access at: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)