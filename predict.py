import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import json
import cv2
from PIL import Image
import os

class PlantDiseasePredictor:
    """Fixed prediction module with 128x128 images"""
    
    def __init__(self, model_path='plant_disease_model.h5', 
                 class_names_path='class_names.json',
                 img_size=128):  # Changed to 128
        self.img_size = img_size
        self.model = None
        self.class_names = []
        
        try:
            # Load model
            self.model = load_model(model_path, compile=False)
            self.model.compile(
                optimizer='adam',
                loss='categorical_crossentropy',
                metrics=['accuracy']
            )
            print(f"✓ Model loaded successfully from {model_path}")
            
            # Load class names
            with open(class_names_path, 'r') as f:
                self.class_names = json.load(f)
            print(f"✓ Loaded {len(self.class_names)} classes")
            
            # Warm up model
            dummy_input = np.random.rand(1, self.img_size, self.img_size, 3).astype('float32')
            _ = self.model.predict(dummy_input, verbose=0)
            print("✓ Model ready for prediction")
            
        except FileNotFoundError as e:
            print(f"❌ Error: {e}")
            print("Please train the model first: python model_training.py")
            raise
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise
    
    def preprocess_image(self, img_input):
        """Preprocess image with better quality"""
        try:
            # Load image
            if isinstance(img_input, str):
                if not os.path.exists(img_input):
                    raise FileNotFoundError(f"Image not found: {img_input}")
                img = Image.open(img_input).convert('RGB')
            elif isinstance(img_input, np.ndarray):
                img = Image.fromarray(img_input).convert('RGB')
            elif isinstance(img_input, Image.Image):
                img = img_input.convert('RGB')
            else:
                raise ValueError(f"Unsupported input type: {type(img_input)}")
            
            # High-quality resize
            img = img.resize((self.img_size, self.img_size), Image.Resampling.LANCZOS)
            
            # Convert to array
            img_array = np.array(img, dtype='float32')
            
            # Normalize
            img_array = img_array / 255.0
            
            # Add batch dimension
            img_array = np.expand_dims(img_array, axis=0)
            
            return img_array
            
        except Exception as e:
            print(f"❌ Error preprocessing image: {e}")
            raise
    
    def parse_class_name(self, class_name):
        """Parse class name to extract plant and disease"""
        try:
            if '___' in class_name:
                parts = class_name.split('___')
                plant = parts[0].strip()
                disease = parts[1].replace('_', ' ').strip()
            else:
                plant = class_name
                disease = "Unknown"
            
            return {'plant': plant, 'disease': disease}
        except:
            return {'plant': "Unknown", 'disease': class_name}
    
    def predict(self, img_input, top_k=3):
        """
        Make prediction with confidence boosting
        """
        try:
            # Preprocess
            processed_img = self.preprocess_image(img_input)
            
            # Predict with test-time augmentation for better accuracy
            predictions_list = []
            
            # Original prediction
            pred = self.model.predict(processed_img, verbose=0)[0]
            predictions_list.append(pred)
            
            # Flip horizontal for augmentation
            flipped = np.flip(processed_img, axis=2)
            pred_flip = self.model.predict(flipped, verbose=0)[0]
            predictions_list.append(pred_flip)
            
            # Average predictions
            final_predictions = np.mean(predictions_list, axis=0)
            
            # Apply temperature scaling for better confidence
            temperature = 1.5
            final_predictions = np.exp(np.log(final_predictions + 1e-10) / temperature)
            final_predictions = final_predictions / np.sum(final_predictions)
            
            # Get top k
            top_indices = np.argsort(final_predictions)[-top_k:][::-1]
            
            # Build results
            top_predictions = []
            for idx in top_indices:
                class_name = self.class_names[idx]
                confidence = float(final_predictions[idx])
                parsed = self.parse_class_name(class_name)
                
                top_predictions.append({
                    'class': class_name,
                    'plant': parsed['plant'],
                    'disease': parsed['disease'],
                    'confidence': confidence
                })
            
            result = {
                'success': True,
                'primary_prediction': top_predictions[0],
                'top_predictions': top_predictions,
                'model_info': {
                    'num_classes': len(self.class_names),
                    'input_size': self.img_size
                }
            }
            
            return result
            
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            import traceback
            traceback.print_exc()
            
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_model_info(self):
        """Get model information"""
        if self.model is None:
            return None
        
        return {
            'num_classes': len(self.class_names),
            'classes': self.class_names,
            'input_shape': (self.img_size, self.img_size, 3),
            'total_params': self.model.count_params()
        }

# Testing
if __name__ == "__main__":
    print("="*60)
    print("🌱 Testing Plant Disease Predictor")
    print("="*60)
    
    try:
        predictor = PlantDiseasePredictor()
        info = predictor.get_model_info()
        print(f"\n📊 Model Info:")
        print(f"   Classes: {info['num_classes']}")
        print(f"   Input Size: {info['input_shape']}")
        print(f"   Parameters: {info['total_params']:,}")
        print("\n✓ Predictor ready!")
        print("="*60)
    except Exception as e:
        print(f"❌ Error: {e}")