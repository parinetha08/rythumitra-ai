from deep_translator import GoogleTranslator
from langdetect import detect

def detect_language(text):
    """
    Detects the language of the input text.
    Safely falls back to English if detection fails due to emojis, numbers, or short queries.
    """
    if not text or not str(text).strip():
        return "en"
        
    try:
        # Strip spaces and take a sample for cleaner language profiling
        cleaned_text = str(text).strip()
        return detect(cleaned_text)
    except Exception:
        # Fallback to English if langdetect gets confused by symbols, numbers, or emojis
        return "en"

def translate_to_english(text):
    """
    Translates input text from any language into English.
    """
    if not text or not str(text).strip():
        return ""
        
    try:
        return GoogleTranslator(
            source="auto",
            target="en"
        ).translate(text)
    except Exception as e:
        print(f"⚠️ Translation to English failed: {e}")
        return text

def translate_to_language(text, lang):
    """
    Translates text from English back to the farmer's native language code (e.g., 'te', 'hi').
    """
    if not text or not str(text).strip():
        return ""
        
    # Map common language names to ISO 639-1 language codes just in case
    lang_map = {
        "telugu": "te",
        "te": "te",
        "hindi": "hi",
        "hi": "hi",
        "english": "en",
        "en": "en"
    }
    
    target_lang = lang_map.get(str(lang).lower().strip(), "en")
    
    # If target language is already English, bypass translation completely to save API latency
    if target_lang == "en":
        return text

    try:
        return GoogleTranslator(
            source="auto",
            target=target_lang
        ).translate(text)
    except Exception as e:
        print(f"⚠️ Translation to target language '{target_lang}' failed: {e}")
        return text