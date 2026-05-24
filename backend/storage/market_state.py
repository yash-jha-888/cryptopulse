import asyncio
from collections import deque
from typing import Deque

from backend.models import AnomalyEvent, Ticker


class MarketState:
    """Small in-memory state store for live MVP data."""

    def __init__(self, anomaly_limit: int) -> None:
        self._tickers: dict[str, Ticker] = {}
        self._anomalies: Deque[AnomalyEvent] = deque(maxlen=anomaly_limit)
        self._subscribers: set[asyncio.Queue[dict]] = set()
        self._lock = asyncio.Lock()

    async def update_ticker(self, ticker: Ticker) -> None:
        async with self._lock:
            self._tickers[ticker.symbol] = ticker
        await self.broadcast({"type": "ticker", "data": ticker.model_dump(mode="json")})

    async def add_anomaly(self, anomaly: AnomalyEvent) -> None:
        async with self._lock:
            self._anomalies.appendleft(anomaly)
        await self.broadcast({"type": "anomaly", "data": anomaly.model_dump(mode="json")})

    async def get_tickers(self) -> list[Ticker]:
        async with self._lock:
            return list(self._tickers.values())

    async def get_anomalies(self) -> list[AnomalyEvent]:
        async with self._lock:
            return list(self._anomalies)

    async def subscribe(self) -> asyncio.Queue[dict]:
        queue: asyncio.Queue[dict] = asyncio.Queue(maxsize=100)
        async with self._lock:
            self._subscribers.add(queue)
        return queue

    async def unsubscribe(self, queue: asyncio.Queue[dict]) -> None:
        async with self._lock:
            self._subscribers.discard(queue)

    async def broadcast(self, message: dict) -> None:
        async with self._lock:
            subscribers = list(self._subscribers)

        for queue in subscribers:
            try:
                queue.put_nowait(message)
            except asyncio.QueueFull:
                # Drop stale realtime messages for slow clients; REST remains the source of truth.
                continue
