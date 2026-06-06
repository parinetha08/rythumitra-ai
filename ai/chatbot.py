import csv
import datetime
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

from .crop_advisor import recommend_crop
from .translator import translate_to_english
from .weather_services import get_weather

load_dotenv()

GREETINGS = {"hi", "hii", "hello", "hey", "namaste", "namaskaram"}
GROQ_MODEL_ALIASES = {
    "groq-llama-2.1-mini": "llama-3.1-8b-instant",
    "llama2-70b-4096": "llama-3.3-70b-versatile",
    "mixtral-8x7b-32768": "llama-3.1-8b-instant",
}


class FarmerChatbot:
    def __init__(self):
        self.rag = None
        if (Path(__file__).resolve().parents[1] / "vector_db").exists():
            try:
                from .rag_pipeline import rag_pipeline

                self.rag = rag_pipeline()
            except Exception as e:
                self._log_call("RAG initialization", err=str(e))

        self.groq_api_key = os.getenv("GROQ_API_KEY")
        configured_model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.groq_model = GROQ_MODEL_ALIASES.get(configured_model, configured_model)
        self.groq_url = os.getenv(
            "GROQ_API_URL",
            "https://api.groq.com/openai/v1/chat/completions",
        )
        self.use_groq = bool(self.groq_api_key)

    def _log_call(self, query, answer=None, err=None):
        try:
            log_path = Path(__file__).resolve().parents[1] / "ai_chat_calls.log"
            with open(log_path, "a", encoding="utf-8") as log_file:
                ts = datetime.datetime.utcnow().isoformat()
                if err:
                    log_file.write(f"{ts}\tERROR\t{err}\tQUERY: {query}\n")
                else:
                    snippet = (answer or "").replace("\n", " ")[:800]
                    log_file.write(f"{ts}\tOK\tQUERY: {query}\tRESPONSE_SNIPPET: {snippet}\n")
        except Exception:
            pass

    def _groq_payload(self, prompt, model):
        return {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are RythuMitra AI. Always answer in English. "
                        "Give simple, practical farming guidance for Telangana farmers."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.4,
            "max_tokens": 300,
        }

    def _ask_groq(self, prompt):
        headers = {
            "Authorization": f"Bearer {self.groq_api_key}",
            "Content-Type": "application/json",
        }
        models_to_try = list(
            dict.fromkeys(
                [
                    self.groq_model,
                    "llama-3.1-8b-instant",
                    "llama-3.3-70b-versatile",
                ]
            )
        )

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
        if isinstance(data, dict) and data.get("choices"):
            message = data["choices"][0].get("message", {})
            if message.get("content"):
                return message["content"]

        raise ValueError(f"Unexpected Groq response format: {json.dumps(data)}")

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
            row for row in rows if row.get("Crop", "").strip().lower() in query_words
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

    def _weather_answer(self, query):
        normalized = query.strip().lower()
        if not any(word in normalized for word in ("weather", "rain", "temperature")):
            return None

        words = query.replace("?", " ").replace(",", " ").split()
        city = "Hyderabad"
        ignored_words = {"weather", "rain", "temperature", "in", "for", "the", "is", "what"}
        for word in words:
            clean_word = word.strip()
            if clean_word and clean_word.lower() not in ignored_words:
                city = clean_word
                break

        return get_weather(city)

    def _crop_recommendation_answer(self, query):
        normalized = query.strip().lower()
        if not any(word in normalized for word in ("recommend", "crop to grow", "season")):
            return None

        season = "kharif"
        if "rabi" in normalized:
            season = "rabi"
        elif "summer" in normalized:
            season = "summer"

        crops, status = recommend_crop(season)
        return f"{status}\nRecommended crops: {', '.join(crops)}."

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

    def ask(self, query):
        if not query or not query.strip():
            return "Please type a farming question."

        normalized_query = query.strip().lower()

        if normalized_query in GREETINGS:
            answer = self._fallback_answer(query)
            self._log_call(query, answer)
            return answer

        for local_handler in (
            self._market_price_answer,
            self._weather_answer,
            self._crop_recommendation_answer,
        ):
            answer = local_handler(query)
            if answer:
                self._log_call(query, answer)
                return answer

        english_query = translate_to_english(query)
        context = ""
        if self.rag is not None:
            try:
                context = self.rag.retrieve_context(english_query)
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
