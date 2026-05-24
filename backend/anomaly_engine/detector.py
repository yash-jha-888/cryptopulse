import uuid
from collections import defaultdict, deque
from typing import Deque

import numpy as np
from sklearn.ensemble import IsolationForest

from backend.models import AnomalyEvent, FeatureVector


class IsolationForestDetector:
    """Per-symbol IsolationForest detector trained on a rolling feature window."""

    def __init__(self, min_samples: int, window_size: int, contamination: float) -> None:
        self.min_samples = min_samples
        self.window_size = window_size
        self.contamination = contamination
        self._windows: dict[str, Deque[list[float]]] = defaultdict(lambda: deque(maxlen=window_size))

    def score(self, features: FeatureVector) -> AnomalyEvent | None:
        vector = self._to_vector(features)
        window = self._windows[features.symbol]
        window.append(vector)

        if len(window) < self.min_samples:
            return None

        matrix = np.array(window, dtype=float)
        model = IsolationForest(
            n_estimators=100,
            contamination=self.contamination,
            random_state=42,
        )
        model.fit(matrix)

        raw_score = float(model.decision_function([vector])[0])
        prediction = int(model.predict([vector])[0])
        anomaly_score = float(-raw_score)

        return AnomalyEvent(
            id=str(uuid.uuid4()),
            symbol=features.symbol,
            price=features.price,
            score=anomaly_score,
            is_anomaly=prediction == -1,
            features=features,
            event_time=features.event_time,
        )

    @staticmethod
    def _to_vector(features: FeatureVector) -> list[float]:
        return [
            features.price_change_pct,
            features.rolling_volatility,
            features.volume_spike_ratio,
            features.trade_frequency,
        ]
