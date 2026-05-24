from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect

from backend.api.dependencies import LLMServiceDep, MarketStateDep
from backend.models import AnomalyEvent, ExplanationRequest, ExplanationResponse, Ticker

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/tickers", response_model=list[Ticker])
async def get_tickers(market_state: MarketStateDep) -> list[Ticker]:
    return await market_state.get_tickers()


@router.get("/anomalies", response_model=list[AnomalyEvent])
async def get_anomalies(market_state: MarketStateDep) -> list[AnomalyEvent]:
    return await market_state.get_anomalies()


@router.post("/explanations", response_model=ExplanationResponse)
async def explain_anomaly(
    request: ExplanationRequest,
    llm_service: LLMServiceDep,
) -> ExplanationResponse:
    try:
        explanation = await llm_service.explain(request.anomaly)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Ollama explanation failed: {exc}") from exc

    return ExplanationResponse(
        anomaly_id=request.anomaly.id,
        explanation=explanation,
        model=llm_service.model,
    )


@router.websocket("/ws")
async def websocket_updates(websocket: WebSocket, market_state: MarketStateDep) -> None:
    await websocket.accept()
    queue = await market_state.subscribe()
    try:
        await websocket.send_json(
            {
                "type": "snapshot",
                "data": {
                    "tickers": [ticker.model_dump(mode="json") for ticker in await market_state.get_tickers()],
                    "anomalies": [anomaly.model_dump(mode="json") for anomaly in await market_state.get_anomalies()],
                },
            }
        )
        while True:
            message = await queue.get()
            await websocket.send_json(message)
    except WebSocketDisconnect:
        return
    finally:
        await market_state.unsubscribe(queue)
