from deep_translator import GoogleTranslator
import time
from functools import lru_cache
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RealTimeTranslator:
    """
    Fixed real-time translation with robust error handling
    """
    
    SUPPORTED_LANGUAGES = {
        'en': {'name': 'English', 'native': 'English'},
        'hi': {'name': 'Hindi', 'native': 'हिन्दी'},
        'ta': {'name': 'Tamil', 'native': 'தமிழ்'},
        'ml': {'name': 'Malayalam', 'native': 'മലയാളം'}
    }
    
    def __init__(self):
        self.cache = {}
        self.translator_instances = {}
        
        # Pre-create translator instances
        for lang_code in self.SUPPORTED_LANGUAGES.keys():
            if lang_code != 'en':
                try:
                    self.translator_instances[lang_code] = GoogleTranslator(source='en', target=lang_code)
                except Exception as e:
                    logger.error(f"Failed to create translator for {lang_code}: {e}")
    
    def translate_text(self, text, target_lang='en', source_lang='en'):
        """
        Translate text with robust error handling
        """
        try:
            # Skip if same language or empty
            if target_lang == source_lang or not text or text.strip() == '':
                return text
            
            # Skip if target is English
            if target_lang == 'en':
                return text
            
            # Create cache key
            cache_key = f"{source_lang}_{target_lang}_{text[:100]}"
            
            # Check cache
            if cache_key in self.cache:
                return self.cache[cache_key]
            
            # Get or create translator
            if target_lang not in self.translator_instances:
                self.translator_instances[target_lang] = GoogleTranslator(source=source_lang, target=target_lang)
            
            translator = self.translator_instances[target_lang]
            
            # Translate with retry
            max_retries = 2
            for attempt in range(max_retries):
                try:
                    translated = translator.translate(text)
                    
                    # Cache result
                    self.cache[cache_key] = translated
                    
                    # Small delay to prevent rate limiting
                    time.sleep(0.05)
                    
                    return translated
                except Exception as e:
                    if attempt == max_retries - 1:
                        logger.warning(f"Translation failed after {max_retries} attempts: {e}")
                        return text
                    time.sleep(0.2)
            
            return text
            
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text
    
    def translate_dict(self, data_dict, target_lang='en', source_lang='en'):
        """
        Translate dictionary recursively
        """
        if target_lang == source_lang or target_lang == 'en':
            return data_dict
        
        translated = {}
        
        for key, value in data_dict.items():
            try:
                if isinstance(value, str):
                    # Translate string values
                    translated[key] = self.translate_text(value, target_lang, source_lang)
                elif isinstance(value, list):
                    # Translate list items
                    translated[key] = self.translate_list(value, target_lang, source_lang)
                elif isinstance(value, dict):
                    # Recursively translate nested dicts
                    translated[key] = self.translate_dict(value, target_lang, source_lang)
                else:
                    # Keep non-string values as is
                    translated[key] = value
            except Exception as e:
                logger.error(f"Error translating key {key}: {e}")
                translated[key] = value
        
        return translated
    
    def translate_list(self, items, target_lang='en', source_lang='en'):
        """Translate list of strings"""
        if target_lang == source_lang or target_lang == 'en':
            return items
        
        translated_items = []
        for item in items:
            try:
                if isinstance(item, str):
                    translated_items.append(self.translate_text(item, target_lang, source_lang))
                else:
                    translated_items.append(item)
            except Exception as e:
                logger.error(f"Error translating list item: {e}")
                translated_items.append(item)
        
        return translated_items
    
    def batch_translate(self, texts, target_lang='en', source_lang='en'):
        """
        Batch translate multiple texts efficiently
        """
        if target_lang == source_lang or target_lang == 'en':
            return texts
        
        results = []
        for text in texts:
            results.append(self.translate_text(text, target_lang, source_lang))
            time.sleep(0.05)  # Rate limiting
        
        return results
    
    def get_language_info(self, lang_code):
        """Get language information"""
        return self.SUPPORTED_LANGUAGES.get(lang_code, {
            'name': 'Unknown',
            'native': 'Unknown'
        })
    
    def get_all_languages(self):
        """Get all supported languages"""
        return self.SUPPORTED_LANGUAGES
    
    def clear_cache(self):
        """Clear translation cache"""
        self.cache.clear()
        logger.info("Translation cache cleared")

# Global translator instance
_translator_instance = None

def get_translator():
    """Get or create global translator instance"""
    global _translator_instance
    if _translator_instance is None:
        _translator_instance = RealTimeTranslator()
        logger.info("Translator instance created")
    return _translator_instance

# Testing
if __name__ == "__main__":
    print("="*60)
    print("Testing Real-time Translation")
    print("="*60)
    
    translator = RealTimeTranslator()
    
    test_texts = [
        "Plant disease detected",
        "Apply fungicide to affected leaves",
        "Water at base of plants early morning",
        "Remove infected plant parts immediately"
    ]
    
    for text in test_texts:
        print(f"\nOriginal: {text}")
        print(f"Hindi: {translator.translate_text(text, target_lang='hi')}")
        print(f"Tamil: {translator.translate_text(text, target_lang='ta')}")
        print(f"Malayalam: {translator.translate_text(text, target_lang='ml')}")
        print("-"*60)
    
    print("\n✓ Translation test completed!")