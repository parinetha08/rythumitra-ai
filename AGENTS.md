# AGENTS.md

## RythuMitra-AI Agent Architecture

### Overview

RythuMitra-AI uses a modular multi-agent architecture where each component handles a specific agricultural service.

---

# Agent 1: AI Chatbot Agent

## Purpose
Acts as the main conversational assistant for farmers.

## Responsibilities
- Answer farmer queries
- Provide agricultural guidance
- Use RAG for accurate responses
- Handle multilingual interactions

## Files

```text
ai/chatbot.py
ai/prompt_templates.py
frontend/chatbot_ui.py
```

---

# Agent 2: RAG Agent

## Purpose
Retrieve relevant information from agricultural datasets.

## Responsibilities
- Generate embeddings
- Store vectors
- Retrieve context
- Support chatbot responses

## Files

```text
ai/rag_pipeline.py
ai/embeddings.py
ai/vector_store.py
```

---

# Agent 3: Crop Recommendation Agent

## Purpose
Recommend suitable crops based on farming conditions.

## Responsibilities
- Analyze soil conditions
- Analyze weather conditions
- Recommend crops
- Suggest growing seasons

## Files

```text
modules/crop_recommendation.py
modules/season_predictor.py
frontend/crop_ui.py
```

---

# Agent 4: Weather Agent

## Purpose
Provide weather forecasts and farming recommendations.

## Responsibilities
- Fetch weather information
- Generate alerts
- Recommend farming actions

## Files

```text
modules/weather_service.py
frontend/weather_ui.py
```

---

# Agent 5: Market Intelligence Agent

## Purpose
Provide market prices and trends.

## Responsibilities
- Display crop prices
- Show mandi information
- Analyze market trends

## Files

```text
modules/market_prices.py
frontend/market_ui.py
```

---

# Agent 6: Government Schemes Agent

## Purpose
Help farmers access government support schemes.

## Responsibilities
- Display scheme details
- Show eligibility criteria
- Explain benefits

## Files

```text
modules/schemes_engine.py
frontend/schemes_ui.py
```

---

# Agent 7: Nearby Services Agent

## Purpose
Locate nearby agricultural facilities.

## Responsibilities
- Seed store lookup
- Fertilizer shop lookup
- Warehouse information
- Map visualization

## Files

```text
modules/nearby_services.py
frontend/nearby_services_ui.py
maps/folium_map.py
```

---

# Agent 8: Disease Detection Agent

## Purpose
Identify crop diseases from uploaded images.

## Responsibilities
- Analyze crop images
- Predict disease
- Suggest treatments

## Files

```text
ai/disease_detector.py
frontend/disease_ui.py
```

---

# Agent 9: Database Agent

## Purpose
Manage application data.

## Responsibilities
- Database initialization
- CRUD operations
- Data storage
- Data retrieval

## Files

```text
backend/database.py
database/schema.sql
```

### Managed Tables

```text
farmers
schemes
crop_prices
weather_logs
feedback
```

---

# Backend Integration Agent

## Purpose
Connect all modules together.

## Responsibilities
- API management
- Module communication
- Error handling
- System integration

## Files

```text
backend/api.py
backend/config.py
backend/utils.py
app.py
```

---

# Data Sources

## Crop Data

```text
data/crops/
```

## Weather Data

```text
data/weather/
```

## Market Data

```text
data/market/
```

## Scheme Data

```text
data/schemes/
```

## Vendor Data

```text
data/vendors/
```

---

# Team Responsibilities

| Team Member | Role |
|-------------|------|
| Parinetha | Frontend & UI |
| Nikitha | AI Chatbot & RAG |
| Pramodini | Crop & Weather |
| Harshini | Market & Nearby Services |
| Samiya | Backend, Database & Integration |

---

# Future Enhancements

- Voice Assistant
- Yield Prediction
- Pest Prediction
- Market Forecasting
- Regional Language Support

---

# Conclusion

The RythuMitra-AI agent architecture enables modular development, scalability, maintainability, and efficient collaboration among all project modules.
