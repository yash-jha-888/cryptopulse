from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.anomaly_engine import IsolationForestDetector
from backend.api.routes import router
from backend.config import get_settings
from backend.features import RollingFeatureCalculator
from backend.ingestion import BinanceIngestionService
from backend.llm import OllamaExplanationService
from backend.logging_config import configure_logging
from backend.storage.market_state import MarketState


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    configure_logging(settings.log_level)

    market_state = MarketState(anomaly_limit=settings.anomaly_feed_limit)
    feature_calculator = RollingFeatureCalculator(window_size=settings.feature_window_size)
    detector = IsolationForestDetector(
        min_samples=settings.detector_min_samples,
        window_size=settings.feature_window_size,
        contamination=settings.detector_contamination,
    )
    ingestion_service = BinanceIngestionService(
        symbols=settings.symbols,
        ws_base_url=settings.binance_ws_base_url,
        feature_calculator=feature_calculator,
        detector=detector,
        market_state=market_state,
    )

    app.state.market_state = market_state
    app.state.llm_service = OllamaExplanationService(
        base_url=settings.ollama_base_url,
        model=settings.ollama_model,
        timeout_seconds=settings.ollama_timeout_seconds,
    )
    app.state.ingestion_service = ingestion_service

    ingestion_service.start()
    try:
        yield
    finally:
        await ingestion_service.stop()


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(router, prefix="/api")
    return app


app = create_app()
