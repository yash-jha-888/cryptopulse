# CryptoPulse

CryptoPulse V1 is a local-first real-time crypto anomaly detection MVP. It ingests Binance ticker streams for BTC, ETH, and SOL, calculates rolling features, scores anomalies with Isolation Forest, and exposes live updates to a React dashboard.

## Architecture

- `backend/ingestion`: Binance websocket client.
- `backend/features`: rolling price, volatility, volume, and trade-frequency features.
- `backend/anomaly_engine`: per-symbol IsolationForest scoring over a rolling window.
- `backend/storage`: in-memory state for current tickers, anomaly feed, and websocket subscribers.
- `backend/llm`: Ollama explanation service using the configured local model.
- `backend/api`: REST and websocket routes.
- `frontend/src`: React dashboard, websocket hook, Zustand store, and API service.

This MVP intentionally uses in-memory state and one backend process. That keeps the local development loop simple while preserving module boundaries for future storage, model, and ingestion upgrades.

## Local Run

Create a local environment file:

```bash
cp .env.example .env
```

Start Ollama separately and make sure the configured model is available:

```bash
ollama pull mistral:7b-instruct-q4_K_M
```

Run the app:

```bash
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/health
- API docs: http://localhost:8000/docs

## Environment

Key settings are defined in `.env.example`. When the backend runs in Docker, `OLLAMA_BASE_URL` should usually point at `http://host.docker.internal:11434` so the container can reach Ollama on the host.
