from transformers import pipeline

from ai.rag_pipeline import RAGPipeline
from ai.translator import (
    detect_language,
    translate_to_english,
    translate_to_language
)

class FarmerChatbot:

    def __init__(self):

        self.rag = RAGPipeline()

        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )

    def ask(self, query):

        user_lang = detect_language(query)

        english_query = translate_to_english(
            query
        )

        context = self.rag.retrieve_context(
            english_query
        )

        prompt = f"""
Context:
{context}

Question:
{english_query}

Answer:
"""

        response = self.llm(
            prompt,
            max_new_tokens=200
        )

        answer = response[0]["generated_text"]

        return translate_to_language(
            answer,
            user_lang
        )