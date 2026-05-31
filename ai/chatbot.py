import os
import json
import datetime
import csv
from pathlib import Path

import requests
from dotenv import load_dotenv

# FIX 1: Use relative dot (.) imports so Windows doesn't throw ModuleNotFoundError
from .rag_pipeline import rag_pipeline, RAGPipeline 
from .translator import detect_language, translate_to_english, translate_to_language
from .speech_to_text import transcribe_audio
from .text_to_speech import generate_speech
from .prompt_templates import farmer_prompt
from .crop_advisor import recommend_crop
from .weather_services import get_weather

from ai.rag_pipeline import RAGPipeline
from ai.translator import (
    translate_to_english
)

load_dotenv()

GREETINGS = {"hi", "hii", "hello", "hey", "namaste", "namaskaram"}
GROQ_MODEL_ALIASES = {
    "groq-llama-2.1-mini": "llama-3.1-8b-instant",
    "llama2-70b-4096": "llama-3.3-70b-versatile",
    "mixtral-8x7b-32768": "llama-3.1-8b-instant",
}
class FarmerChatbot:
    def __init__(self):
        # FIX 2: Call the lowercase function setup matching your rag_pipeline.py file
        self.rag = rag_pipeline()
        
        # Initializing the text generator model (Flan-T5)
        print("🤖 Loading Flan-T5 text engine...")
        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        self.rag = None
        if (Path(__file__).resolve().parents[1] / "vector_db").exists():
            try:
                self.rag = RAGPipeline()
            except Exception as e:
                self._log_call("RAG initialization", err=str(e))

        self.groq_api_key = os.getenv("GROQ_API_KEY")
        configured_model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.groq_model = GROQ_MODEL_ALIASES.get(configured_model, configured_model)
        self.groq_url = os.getenv("GROQ_API_URL", "https://api.groq.com/openai/v1/chat/completions")

        self.use_groq = bool(self.groq_api_key)

    def _log_call(self, query, answer=None, err=None):
        try:
            with open(Path(__file__).resolve().parents[1] / "ai_chat_calls.log", "a", encoding="utf-8") as f:
                ts = datetime.datetime.utcnow().isoformat()
                if err:
                    f.write(f"{ts}\tERROR\t{err}\tQUERY: {query}\n")
                else:
                    snippet = (answer or "").replace("\n", " ")[:800]
                    f.write(f"{ts}\tOK\tQUERY: {query}\tRESPONSE_SNIPPET: {snippet}\n")
        except Exception:
            pass

    def _groq_payload(self, prompt, model):
        if self.groq_url.rstrip("/").endswith("/responses"):
            return {
                "model": model,
                "input": prompt
            }

        return {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are RythuMitra AI. Always answer in English. Give simple, practical farming guidance for Telangana farmers."
                },
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.4,
            "max_tokens": 300
        }

    def _ask_groq(self, prompt):
        headers = {
            "Authorization": f"Bearer {self.groq_api_key}",
            "Content-Type": "application/json"
        }
        models_to_try = list(dict.fromkeys([
            self.groq_model,
            "llama-3.1-8b-instant",
            "llama-3.3-70b-versatile",
        ]))

        last_error = None
        for model in models_to_try:
            payload = self._groq_payload(prompt, model)
            response = requests.post(self.groq_url, headers=headers, json=payload, timeout=60)
            try:
                response.raise_for_status()
                self.groq_model = model
                break
            except requests.HTTPError as e:
                last_error = e
                if response.status_code == 404:
                    continue
                raise
        else:
            raise last_error

        data = response.json()

        if isinstance(data, dict):
            if "choices" in data and data["choices"]:
                message = data["choices"][0].get("message", {})
                if "content" in message:
                    return message["content"]
            if "output" in data and isinstance(data["output"], list) and data["output"]:
                first = data["output"][0]
                if isinstance(first, dict):
                    if "content" in first:
                        if isinstance(first["content"], list):
                            return first["content"][0]
                        return first["content"]
                    if "text" in first:
                        return first["text"]
                if isinstance(first, str):
                    return first
            if "response" in data:
                return data["response"]

        raise ValueError(f"Unexpected Groq response format: {json.dumps(data)})")

    def _market_price_answer(self, query):
        normalized = query.strip().lower()
        if "market" not in normalized and "price" not in normalized:
            return None

        prices_path = Path(__file__).resolve().parents[1] / "data" / "market" / "crop_prices.csv"
        if not prices_path.exists():
            return (
                "Market price data is not available right now. "
                "Please open the Market Prices page or ask again with a crop name."
            )

        with open(prices_path, newline="", encoding="utf-8") as price_file:
            rows = list(csv.DictReader(price_file))

        if not rows:
            return "Market price data is empty right now. Please check again later."

        query_words = set(normalized.replace(",", " ").replace("?", " ").split())
        matching_rows = [
            row for row in rows
            if row.get("Crop", "").strip().lower() in query_words
        ]
        selected_rows = matching_rows or rows

        lines = ["Current available market prices:"]
        for row in selected_rows:
            crop = row.get("Crop", "Crop")
            market = row.get("Market", "Market")
            price = row.get("Price", "N/A")
            lines.append(f"- {crop} in {market}: Rs {price} per quintal")

        if not matching_rows:
            lines.append("Tell me a crop name like Rice, Cotton, Maize, or Tomato for a specific price.")

        return "\n".join(lines)

    def _fallback_answer(self, query):
        normalized = query.strip().lower()

        if normalized in GREETINGS:
            return (
                "Hello farmer! I can help with crop selection, soil care, irrigation, "
                "weather precautions, market prices, schemes, and crop disease doubts. "
                "Tell me your crop, district, and problem."
            )

        if "disease" in normalized or "pest" in normalized:
            return (
                "Please send the crop name, district, affected plant part, and a clear photo if possible. "
                "Until the problem is identified, use pesticides only after confirming the pest or disease. "
                "Remove badly affected leaves, keep the field from staying too wet, and tell me what pesticide "
                "or fertilizer was used recently."
            )

        if "fertilizer" in normalized or "soil" in normalized:
            return (
                "For fertilizer advice, share the crop, crop age, soil type, district, and any soil test result. "
                "As a safe first step, avoid overusing urea and keep irrigation balanced so nutrients are not wasted."
            )

        if "weather" in normalized or "rain" in normalized:
            return (
                "For weather-based advice, share your district and crop. If rain is expected, pause pesticide spraying, "
                "check drainage, and protect harvested produce from moisture."
            )

        return (
            "Please share your crop name, district, crop stage, and what help you need. "
            "You can ask things like 'cotton pest in Warangal', 'rice fertilizer schedule', "
            "'tomato market price', or 'weather advice for maize'."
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

    def ask(self, query):

        normalized_query = query.strip().lower()

        if normalized_query in GREETINGS:
            answer = self._fallback_answer(query)
            self._log_call(query, answer)
            return answer

        local_answer = self._market_price_answer(query)
        if local_answer:
            self._log_call(query, local_answer)
            return local_answer

        english_query = translate_to_english(
            query
        )

        context = ""
        if self.rag is not None:
            try:
                context = self.rag.retrieve_context(
                    english_query
                )
            except Exception as e:
                self._log_call(query, err=f"RAG retrieval failed: {e}")

        prompt = f"""
Context:
{context}

Question:
{english_query}

Answer:
"""

        try:
            if self.use_groq:
                answer = self._ask_groq(prompt)
            else:
                answer = self._fallback_answer(english_query)

            self._log_call(query, answer)
            return answer
        except Exception as e:
            self._log_call(query, err=str(e))
            return (
                "I could not reach the AI model for this message. "
                "Please check your Groq API key, model name, and internet connection, then try again."
            )
