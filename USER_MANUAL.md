# RythuMitra AI User Manual

## Starting the App

1. Install the dependencies from `requirements.txt`.
2. Copy `.env.example` to `.env` and add any API keys needed for live services.
3. Run:

```bash
streamlit run app.py
```

4. Open the local Streamlit URL shown in the terminal.

## Navigation

Use the sidebar to open the main service areas:

- Home or Dashboard for the project overview.
- AI Chatbot for farming questions.
- Crop Planner for crop recommendations.
- Weather for district-level forecasts and advisories.
- Market for price information.
- Schemes for government support information.
- Nearby for agricultural service locations.

## Weather

Weather features need a WeatherAPI.com key in `WEATHERAPI_KEY` or `WEATHER_API_KEY`. If no key is configured, the app shows setup guidance instead of exposing an error.

## AI Chatbot

The chatbot can use `GROQ_API_KEY` and related model settings from `.env`. Keep these values private.

## Troubleshooting

- If a module says an API key is missing, check `.env`.
- If dependencies are missing, rerun `pip install -r requirements.txt`.
- If Streamlit does not start, confirm the virtual environment is active and Python 3.11 is installed.
