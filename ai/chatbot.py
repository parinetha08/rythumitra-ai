from transformers import pipeline

from .rag_pipeline import RAGPipeline
from .weather_service import get_weather
from .schemes_service import get_scheme
from .crop_advisor import recommend_crop
from .market_prices import get_price
from .disease_detector import detect_disease

class FarmerChatbot:

    def __init__(self):

        self.rag = RAGPipeline()

        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )

    def ask(self, query):

        q = query.lower()

        if "weather" in q or "rain" in q:
            return get_weather("Hyderabad")

        elif "scheme" in q or "subsidy" in q:
            return get_scheme(q)

        elif "kharif" in q:
            return recommend_crop("kharif")

        elif "rabi" in q:
            return recommend_crop("rabi")

        elif "price" in q:
            crop = q.split()[-1]
            return get_price(crop)

        elif "yellow" in q or "disease" in q:
            return detect_disease(q)

        else:

            context = self.rag.search(query)

            prompt = f"""
Context:
{context}

Question:
{query}

Answer:
"""

            response = self.llm(
                prompt,
                max_new_tokens=200
            )

            return response[0]["generated_text"]