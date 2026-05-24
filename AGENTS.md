# CryptoPulse Engineering Rules

## Project Goal
Build a real-time crypto anomaly detection platform using:
- Binance websocket streams
- ML anomaly detection
- Local LLM explanations
- FastAPI backend
- React frontend

The system should evolve incrementally from MVP to institutional-grade intelligence platform.

---

## Engineering Principles

- Keep architecture modular and production-oriented.
- Prefer readability over cleverness.
- Avoid overengineering early.
- Separate ingestion, ML, API, and frontend concerns cleanly.
- Use async Python where appropriate.
- Add docstrings and comments for non-obvious logic.
- Never create placeholder fake implementations unless explicitly requested.
- Never silently swallow exceptions.
- Use type hints everywhere possible.

---

## MVP Scope

Version 1 should ONLY include:

### Backend
- Binance websocket ingestion
- Live BTC/ETH/SOL price streaming
- Rolling feature calculations
- Isolation Forest anomaly detection
- Local LLM explanation endpoint
- FastAPI API server

### Frontend
- React dashboard
- Live prices
- Anomaly feed
- AI explanation panel

### Infrastructure
- Docker support
- Environment variable config
- Clean project structure

---

## Tech Stack

### Backend
- Python 3.12
- FastAPI
- websockets
- pandas
- numpy
- scikit-learn
- httpx
- asyncio

### Frontend
- React
- Vite
- TailwindCSS
- Zustand
- Recharts

### AI
- Ollama
- mistral:7b-instruct-q4_K_M

---

## Code Organization

backend/
    ingestion/
    features/
    anomaly_engine/
    llm/
    api/
    models/
    storage/

frontend/
    src/
        components/
        hooks/
        pages/
        services/
        store/

---

## Important Constraints

- Do NOT add authentication yet.
- Do NOT add Kubernetes.
- Do NOT add microservices.
- Do NOT add PostgreSQL yet.
- Do NOT implement trading or execution systems.
- Keep everything runnable locally.

---

## Deliverables

The project should run with:

docker compose up

and provide:
- backend API
- frontend dashboard
- websocket ingestion
- anomaly detection pipeline
