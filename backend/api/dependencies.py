from typing import Annotated

from fastapi import Depends
from starlette.requests import HTTPConnection

from backend.llm import OllamaExplanationService
from backend.storage.market_state import MarketState


def get_market_state(connection: HTTPConnection) -> MarketState:
    return connection.app.state.market_state


def get_llm_service(connection: HTTPConnection) -> OllamaExplanationService:
    return connection.app.state.llm_service


MarketStateDep = Annotated[MarketState, Depends(get_market_state)]
LLMServiceDep = Annotated[OllamaExplanationService, Depends(get_llm_service)]
