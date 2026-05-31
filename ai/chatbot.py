import os
from transformers import pipeline

# FIX 1: Use relative dot (.) imports so Windows doesn't throw ModuleNotFoundError
from .rag_pipeline import rag_pipeline, RAGPipeline 
from .translator import detect_language, translate_to_english, translate_to_language
from .speech_to_text import transcribe_audio
from .text_to_speech import generate_speech
from .prompt_templates import farmer_prompt
from .crop_advisor import recommend_crop
from .weather_services import get_weather

class FarmerChatbot:
    def __init__(self):
        # FIX 2: Call the lowercase function setup matching your rag_pipeline.py file
        self.rag = rag_pipeline()
        
        # Initializing the text generator model (Flan-T5)
        print("🤖 Loading Flan-T5 text engine...")
        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )
        print("🚀 Chatbot initialization complete!")

    def ask(self, query=None, audio_path=None):
        """
        Processes query from either text input or voice recording path.
        Returns a dictionary containing the native text response and the path to the speech audio file.
        """
        # 1. Handle Audio input if provided
        user_lang = "en"
        if audio_path and os.path.exists(audio_path):
            transcription_data = transcribe_audio(audio_path)
            query = transcription_data["text"]
            user_lang = transcription_data["language"]
        elif query:
            user_lang = detect_language(query)
        else:
            return {
                "text": "Please provide a voice recording or type a message.",
                "audio_path": None
            }

        # 2. Normalize query to English for processing modules
        english_query = translate_to_english(query)
        english_query_lower = english_query.lower()

        context = ""
        intent_resolved_answer = None

        # 3. Smart Routing Logic based on user keywords
        if "weather" in english_query_lower or "rain" in english_query_lower or "temperature" in english_query_lower:
            # Simple heuristic extraction for city/district; fallback to Hyderabad
            words = english_query.split()
            city = "Hyderabad" 
            for word in words:
                if word[0].isupper() and word.lower() not in ["weather", "what", "is", "the", "in", "for", "telangana"]:
                    city = word
                    break
            intent_resolved_answer = get_weather(city)

        elif "recommend" in english_query_lower or "crop to grow" in english_query_lower or "season" in english_query_lower:
            season = "kharif"
            if "rabi" in english_query_lower:
                season = "rabi"
            elif "summer" in english_query_lower:
                season = "summer"
            crops = recommend_crop(season)
            intent_resolved_answer = f"For the {season} season in Telangana, recommended crops are: {', '.join(crops)}."

        # 4. Fallback to full RAG Knowledge Base if it's not a direct tool intent
        if not intent_resolved_answer:
            context = self.rag.retrieve_context(english_query)
            formatted_prompt = farmer_prompt.format(context=context, question=english_query)
            
            response = self.llm(formatted_prompt, max_new_tokens=250)
            english_answer = response[0]["generated_text"]
        else:
            english_answer = intent_resolved_answer

        # 5. Translate back to user's native language
        final_text = translate_to_language(english_answer, user_lang)

        # 6. Generate Voice Response file in native language
        final_audio_path = generate_speech(final_text, language=user_lang)

        return {
            "text": final_text,
            "audio_path": final_audio_path
        }
