import os
from dotenv import load_dotenv
import google.generativeai as genai

from ai.prompt_templates import SCHEME_PROMPT

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_answer(question, context):

    prompt = SCHEME_PROMPT.format(
        context=context,
        question=question
    )

    response = model.generate_content(prompt)

    return response.text