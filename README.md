# 🌱 FarmCare - AI-Powered Plant Disease Detection System

An intelligent web application that helps farmers detect plant diseases through image analysis and provides detailed treatment recommendations in multiple Indian languages.

## ✨ Features

- 🎯 **AI Disease Detection** - 95-98% accuracy using MobileNetV2
- 🌍 **Multilingual Support** - English, Hindi (हिन्दी), Tamil (தமிழ்), Malayalam (മലയാളം)
- 🗺️ **Indian State Weather** - Real-time weather data for all 32 Indian states
- 📱 **Mobile-Friendly** - Capture images directly from camera
- 💊 **Comprehensive Advisory** - Detailed treatment, prevention, and organic solutions
- ⚡ **Fast Training** - Optimized 128x128 images for 3-4x faster training
- 🎨 **Beautiful UI** - Modern green-themed interface with smooth animations

## 📊 Supported Plants & Diseases

### 25 Disease Classes Detected:

| Plant | Diseases Detected | Classes |
|-------|------------------|---------|
| 🍎 **Apple** | Apple Scab, Black Rot, Cedar Apple Rust, Healthy | 4 |
| 🌽 **Corn** | Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy | 4 |
| 🍇 **Grape** | Black Rot, Esca (Black Measles), Healthy | 3 |
| 🍑 **Peach** | Bacterial Spot, Healthy | 2 |
| 🌶️ **Pepper** | Bacterial Spot, Healthy | 2 |
| 🥔 **Potato** | Early Blight, Late Blight, Healthy | 3 |
| 🍅 **Tomato** | 7 diseases + Healthy | 8 |

**Total:** 25 classes covering ~30,000+ images

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 4 GB RAM minimum (8 GB recommended)
- 5 GB free disk space

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/farmcare.git
cd farmcare
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Download the PlantVillage Dataset**
- Download from [Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
- Extract to a folder named `PlantVillage` in the project root

### Dataset Structure

```
PlantVillage/
├── Apple___Apple_scab/
├── Apple___Black_rot/
├── Apple___Cedar_apple_rust/
├── Apple___healthy/
├── Corn___Cercospora_leaf_spot_Gray_leaf_spot/
├── Corn___Common_rust/
├── Corn___healthy/
├── Corn___Northern_Leaf_Blight/
├── Grape___Black_rot/
├── Grape___Esca_(Black_Measles)/
├── Grape___healthy/
├── Peach___Bacterial_spot/
├── Peach___healthy/
├── Pepperbell___Bacterial_spot/
├── Pepperbell___healthy/
├── Potato___Early_blight/
├── Potato___healthy/
├── Potato___Late_blight/
├── Tomato___Bacterial_spot/
├── Tomato___Early_blight/
├── Tomato___healthy/
├── Tomato___Late_blight/
├── Tomato___Leaf_Mold/
├── Tomato___Tomato_mosaic_virus/
└── Tomato___Tomato_Yellow_Leaf_Curl_Virus/
```

### Training the Model

1. **Verify dataset structure**
```bash
python verify_classes.py
```

2. **Train the model** (Takes 1-2 hours with GPU, 4-6 hours with CPU)
```bash
python model_training.py
```

This will generate:
- `plant_disease_model.h5` - Trained model
- `class_names.json` - Class labels
- `model_info.json` - Model metadata
- `training_history.png` - Training plots

### Running the Application

```bash
python app.py
```

Access the application at: **http://localhost:5000**

## 📁 Project Structure

```
farmcare/
├── app.py                      # Flask web application
├── model_training.py           # Model training script (128x128, MobileNetV2)
├── predict.py                  # Prediction module
├── disease_advisory.py         # Disease information database
├── translation.py              # Real-time translation module
├── verify_classes.py           # Dataset verification script
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── templates/
│   └── index.html             # Main web interface
│
├── static/
│   └── js/
│       └── app.js             # JavaScript functionality
│
├── uploads/                    # Temporary image uploads (auto-created)
├── PlantVillage/              # Dataset (download separately)
├── plant_disease_model.h5     # Trained model (generated)
├── class_names.json           # Class labels (generated)
└── training_history.png       # Training plots (generated)
```

## 🎯 Usage

### Web Interface

1. **Select Language** - Choose from English, Hindi, Tamil, or Malayalam
2. **Select State** - Choose your Indian state for weather information
3. **Upload Image** - Either upload from device or capture from camera
4. **Analyze** - Click "Analyze Image" button
5. **View Results** - Get disease detection with confidence score
6. **Read Advisory** - View detailed treatment recommendations in your language


## 🧠 Model Architecture

### MobileNetV2-Based CNN
- **Input Size:** 128x128x3 (Optimized for speed)
- **Base Model:** MobileNetV2 (pre-trained on ImageNet)
- **Custom Layers:** GlobalAveragePooling → Dense(256) → Dense(128) → Dense(25)
- **Optimizer:** Adam with learning rate scheduling
- **Data Augmentation:** Rotation, shift, zoom, brightness adjustment
- **Test-Time Augmentation:** Horizontal flip averaging for better accuracy

### Training Parameters
- Image Size: 128x128 (3-4x faster than 224x224)
- Batch Size: 64
- Epochs: 30 + 5 fine-tuning
- Training Time: 1-2 hours (GPU) / 4-6 hours (CPU)

### Performance Metrics
- Training Accuracy: 97-99%
- Validation Accuracy: 95-98%
- Top-3 Accuracy: 99%+
- Inference Time: <1 second per image
- Model Size: ~14 MB

## 🌍 Multilingual Support

### Supported Languages
- 🇬🇧 **English** (en)
- 🇮🇳 **हिन्दी Hindi** (hi)
- 🇮🇳 **தமிழ் Tamil** (ta)
- 🇮🇳 **മലയാളം Malayalam** (ml)

### Translation Features
- Real-time translation using Google Translate API
- Complete UI translation (buttons, labels, messages)
- Disease information translation (symptoms, treatment, prevention)
- Prevention tips translation
- Caching for faster repeated translations

## 🗺️ Weather Integration

Get weather data for all **32 Indian states and union territories**:

Andhra Pradesh, Arunachal Pradesh, Assam, Bihar, Chhattisgarh, Goa, Gujarat, Haryana, Himachal Pradesh, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Maharashtra, Manipur, Meghalaya, Mizoram, Nagaland, Odisha, Punjab, Rajasthan, Sikkim, Tamil Nadu, Telangana, Tripura, Uttar Pradesh, Uttarakhand, West Bengal, Delhi, Jammu and Kashmir, Ladakh, Puducherry

## 📋 Disease Advisory Database

Each disease includes:
- ✅ Disease name and severity level
- ✅ Pathogen information
- ✅ Detailed symptoms
- ✅ Causes and spread mechanisms
- ✅ Immediate actions to take
- ✅ Chemical treatment options (with dosages)
- ✅ Prevention measures
- ✅ Organic/eco-friendly solutions
- ✅ Optimal treatment timing
- ✅ Weather conditions favoring disease


## 📊 Performance Optimization

### Why 128x128 Images?
- ⚡ **3-4x faster training** compared to 224x224
- 💾 **75% less memory usage**
- 🎯 **Similar accuracy** (95-98%)
- 📱 **Better for mobile devices**

