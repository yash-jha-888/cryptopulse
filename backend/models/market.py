from datetime import datetime

from pydantic import BaseModel, Field


class Ticker(BaseModel):
    symbol: str
    price: float
    volume: float
    trade_count: int
    event_time: datetime


class FeatureVector(BaseModel):
    symbol: str
    price: float
    price_change_pct: float
    rolling_volatility: float
    volume_spike_ratio: float
    trade_frequency: float
    event_time: datetime


class AnomalyEvent(BaseModel):
    id: str
    symbol: str
    price: float
    score: float
    is_anomaly: bool
    features: FeatureVector
    event_time: datetime


class ExplanationRequest(BaseModel):
    anomaly: AnomalyEvent


class ExplanationResponse(BaseModel):
    anomaly_id: str
    explanation: str = Field(..., min_length=1)
    model: str
