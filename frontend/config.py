import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_PATH = "database/rythumitra.db"

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

APP_NAME = "RythuMitra AI"