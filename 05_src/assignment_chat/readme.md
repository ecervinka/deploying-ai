# PacePal 🏃 AI Running Assistant
PacePal is a conversational and friendly AI running coach. It is no competition with real running or training apps though... lol

---

# Services
## Weather API
PacePal uses the Open-Meteo API for current weather in natural language.
- `weather_service.py`

---

## Semantic Search
PacePal uses ChromaDB for semantic search over a small running knowledge base. Documents are embedded and stored in ChromaDB. 
- `knowledge_base.py`
- `data/running_tips.txt`

---

## Pace Calculator 
PacePal includes a custom pace calculator function.
- `functions.py`

---

## Guardrails
- revealing the system prompt
- modifying its instructions
- answering questions about cats, dogs, Taylor Swift, horoscopes, or zodiac signs
- `guardrails.py`

---

## Instructions for "running" the app... haha
Run:
```bash
python app.py