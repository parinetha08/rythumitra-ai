from gtts import gTTS

def generate_speech(text, language="en"):

    output_file = "response.mp3"

    tts = gTTS(
        text=text,
        lang=language,
        slow=False
    )

    tts.save(output_file)

    return output_file