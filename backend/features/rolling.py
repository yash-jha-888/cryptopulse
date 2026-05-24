from collections import defaultdict, deque
from typing import Deque

import numpy as np

from backend.models import FeatureVector, Ticker


class RollingFeatureCalculator:
    """Maintains per-symbol rolling windows and emits simple market microstructure features."""

    def __init__(self, window_size: int) -> None:
        self.window_size = window_size
        self._prices: dict[str, Deque[float]] = defaultdict(lambda: deque(maxlen=window_size))
        self._volumes: dict[str, Deque[float]] = defaultdict(lambda: deque(maxlen=window_size))
        self._trade_counts: dict[str, Deque[int]] = defaultdict(lambda: deque(maxlen=window_size))

    def update(self, ticker: Ticker) -> FeatureVector:
        prices = self._prices[ticker.symbol]
        volumes = self._volumes[ticker.symbol]
        trades = self._trade_counts[ticker.symbol]

        previous_price = prices[-1] if prices else ticker.price
        prices.append(ticker.price)
        volumes.append(ticker.volume)
        trades.append(ticker.trade_count)

        price_change_pct = ((ticker.price - previous_price) / previous_price * 100.0) if previous_price else 0.0
        returns = np.diff(np.array(prices, dtype=float)) / np.array(list(prices)[:-1], dtype=float) if len(prices) > 1 else []
        rolling_volatility = float(np.std(returns) * 100.0) if len(returns) else 0.0

        avg_volume = float(np.mean(volumes)) if volumes else ticker.volume
        volume_spike_ratio = float(ticker.volume / avg_volume) if avg_volume else 1.0

        avg_trades = float(np.mean(trades)) if trades else ticker.trade_count
        trade_frequency = float(ticker.trade_count / avg_trades) if avg_trades else 1.0

        return FeatureVector(
            symbol=ticker.symbol,
            price=ticker.price,
            price_change_pct=float(price_change_pct),
            rolling_volatility=rolling_volatility,
            volume_spike_ratio=volume_spike_ratio,
            trade_frequency=trade_frequency,
            event_time=ticker.event_time,
        )
