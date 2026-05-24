import httpx

from backend.models import AnomalyEvent


class OllamaExplanationService:
    def __init__(self, base_url: str, model: str, timeout_seconds: float) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout_seconds = timeout_seconds

    async def explain(self, anomaly: AnomalyEvent) -> str:
        prompt = self._build_prompt(anomaly)
        payload = {"model": self.model, "prompt": prompt, "stream": False}

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(f"{self.base_url}/api/generate", json=payload)
            response.raise_for_status()
            data = response.json()

        explanation = str(data.get("response", "")).strip()
        if not explanation:
            raise ValueError("Ollama returned an empty explanation")
        return explanation

    @staticmethod
    def _build_prompt(anomaly: AnomalyEvent) -> str:
        features = anomaly.features
        return (
            "You are a concise crypto market analyst. Explain this anomaly in 2-3 sentences. "
            "Do not give trading advice.\n\n"
            f"Symbol: {anomaly.symbol.upper()}\n"
            f"Price: {anomaly.price:.6f}\n"
            f"Anomaly score: {anomaly.score:.6f}\n"
            f"Price change %: {features.price_change_pct:.4f}\n"
            f"Rolling volatility: {features.rolling_volatility:.4f}\n"
            f"Volume spike ratio: {features.volume_spike_ratio:.4f}\n"
            f"Trade frequency ratio: {features.trade_frequency:.4f}\n"
        )
