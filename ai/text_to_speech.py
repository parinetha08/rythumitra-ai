import os
import uuid
from gtts import gTTS

def generate_speech(text, language="en"):
    """
    Converts text response into an MP3 audio file using gTTS.
    Handles language mapping cleanly for local Indian languages.
    """
    if not text:
        return None

    # 1. Clean and Map Language Codes
    # Ensures common variants map perfectly to what gTTS expects
    lang_map = {
        "telugu": "te",
        "te": "te",
        "hindi": "hi",
        "hi": "hi",
        "english": "en",
        "en": "en"
    }
    
    # Normalize language input, defaulting to English if unknown
    gtts_lang = lang_map.get(str(language).lower().strip(), "en")

    try:
        # 2. Ensure an outputs directory exists so files don't clutter your project root
        output_dir = "outputs"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # 3. Create a unique filename using a random UUID
        # This stops multiple users from overwriting each other's audio files on the website!
        filename = f"response_{uuid.uuid4().hex[:8]}.mp3"
        output_file = os.path.join(output_dir, filename)

        # 4. Generate and save the speech file
        tts = gTTS(
            text=text,
            lang=gtts_lang,
            slow=False
        )
        tts.save(output_file)
        
        return output_file

    except Exception as e:
        print(f"⚠️ Error generating Text-to-Speech audio: {e}")
        return None