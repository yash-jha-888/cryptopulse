import asyncio
import json
import logging
from datetime import UTC, datetime

import websockets

from backend.anomaly_engine import IsolationForestDetector
from backend.features import RollingFeatureCalculator
from backend.models import Ticker
from backend.storage.market_state import MarketState

logger = logging.getLogger(__name__)


class BinanceIngestionService:
    """Consumes Binance mini ticker streams and pushes scored market events into state."""

    def __init__(
        self,
        symbols: list[str],
        ws_base_url: str,
        feature_calculator: RollingFeatureCalculator,
        detector: IsolationForestDetector,
        market_state: MarketState,
    ) -> None:
        self.symbols = symbols
        self.ws_base_url = ws_base_url
        self.feature_calculator = feature_calculator
        self.detector = detector
        self.market_state = market_state
        self._task: asyncio.Task[None] | None = None
        self._stop_event = asyncio.Event()

    def start(self) -> None:
        if self._task is None or self._task.done():
            self._stop_event.clear()
            self._task = asyncio.create_task(self._run(), name="binance-ingestion")

    async def stop(self) -> None:
        self._stop_event.set()
        if self._task is not None:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                logger.info("Binance ingestion stopped")

    async def _run(self) -> None:
        backoff_seconds = 1
        while not self._stop_event.is_set():
            try:
                await self._connect()
                backoff_seconds = 1
            except asyncio.CancelledError:
                raise
            except Exception:
                logger.exception("Binance ingestion failed; reconnecting in %s seconds", backoff_seconds)
                await asyncio.sleep(backoff_seconds)
                backoff_seconds = min(backoff_seconds * 2, 30)

    async def _connect(self) -> None:
        streams = "/".join(f"{symbol.lower()}@ticker" for symbol in self.symbols)
        url = f"{self.ws_base_url}?streams={streams}"
        logger.info("Connecting to Binance streams: %s", streams)

        async with websockets.connect(url, ping_interval=20, ping_timeout=20) as websocket:
            async for raw_message in websocket:
                if self._stop_event.is_set():
                    break
                await self._handle_message(raw_message)

    async def _handle_message(self, raw_message: str) -> None:
        payload = json.loads(raw_message)
        data = payload.get("data", payload)
        ticker = self._parse_ticker(data)

        await self.market_state.update_ticker(ticker)
        features = self.feature_calculator.update(ticker)
        anomaly = self.detector.score(features)

        if anomaly and anomaly.is_anomaly:
            logger.info("Anomaly detected for %s: score=%s", anomaly.symbol, anomaly.score)
            await self.market_state.add_anomaly(anomaly)

    @staticmethod
    def _parse_ticker(data: dict) -> Ticker:
        event_time_ms = int(data["E"])
        return Ticker(
            symbol=str(data["s"]).lower(),
            price=float(data["c"]),
            volume=float(data["v"]),
            trade_count=int(data["n"]),
            event_time=datetime.fromtimestamp(event_time_ms / 1000, tz=UTC),
        )
