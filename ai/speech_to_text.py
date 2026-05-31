import os
import whisper

print("🎙️ Loading OpenAI Whisper Speech-to-Text model...")
# Load the model globally during startup so it doesn't reload on every single audio request
try:
    model = whisper.load_model("base")
    print("✅ Whisper model loaded successfully.")
except Exception as e:
    print(f"⚠️ Error loading Whisper model: {e}")
    model = None

def transcribe_audio(audio_path):
    """
    Transcribes the input audio file using OpenAI's Whisper model.
    Detects language automatically and extracts the spoken text.
    """
    # 1. Validation check: If path is missing or file doesn't exist, return empty fallback
    if not audio_path or not os.path.exists(audio_path):
        return {
            "text": "",
            "language": "en"
        }

    # 2. Safety check: Ensure the model loaded correctly at startup
    if model is None:
        return {
            "text": "[Speech engine unavailable]",
            "language": "en"
        }

    try:
        # Transcribe audio file
        result = model.transcribe(audio_path)
        
        return {
            "text": result.get("text", "").strip(),
            "language": result.get("language", "en")
        }
    except Exception as e:
        print(f"⚠️ Error transcribing audio file {audio_path}: {e}")
        return {
            "text": "",
            "language": "en"
        }