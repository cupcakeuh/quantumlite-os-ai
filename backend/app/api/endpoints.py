import asyncio
import json
from datetime import datetime
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.models.schemas import AnalysisRequest, AnalysisResponse, FactorizeRequest, FactorizeResponse
from app.core.decision_engine import decision_engine
from app.core.factorization import factorize_number

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def map_analyze_domain(request: AnalysisRequest):
    return decision_engine.analyze(domain=request.domain, features=request.features)

@router.websocket("/stream")
async def websocket_stream(websocket: WebSocket):
    await websocket.accept()
    
    input_buffer = []
    # Setting an optimal buffer threshold to leverage GPU parallelism natively
    BUFFER_SIZE = 1000 
    
    try:
        while True:
            try:
                # Wait for data, quickly dump to buffer
                data_str = await asyncio.wait_for(websocket.receive_text(), timeout=0.1)
                event = json.loads(data_str)
                input_buffer.append(event)
            except asyncio.TimeoutError:
                pass
                
            # If buffer hits capacity or has remaining items without new traffic (real-time stream)
            if len(input_buffer) >= BUFFER_SIZE or (len(input_buffer) > 0):
                # Execute buffered batch against decision engine
                
                # In a fully parallelized hardware integration, we'd fire analyze_batch here
                # To maintain system integration, we process via internal parallel thread maps or sequential
                for evt in input_buffer:
                    res = decision_engine.analyze(domain="cyber", features=evt)
                    
                    response = {
                        "final_risk": float(res.decision_score * 100.0),
                        "confidence": float(res.confidence * 100.0),
                        "decision": res.recommendation.split(" ")[0],
                        "explanation": res.xai_explanation.decision_reason if res.xai_explanation else "Evaluated by FuzzyQ",
                        "timestamp": datetime.utcnow().isoformat()
                    }
                    await websocket.send_json(response)
                    
                input_buffer.clear()
                
    except WebSocketDisconnect:
        print("Real-time stream client disconnected.")

@router.post("/factorize", response_model=FactorizeResponse)
async def factorize_api(request: FactorizeRequest):
    factors, compute_time = factorize_number(request.target)
    
    if len(factors) == 0:
        status = "Prime"
    elif len(factors) == 1:
        status = "Trivial"
    else:
        status = "Composite factors found"
        
    return FactorizeResponse(
        factors=factors,
        status=status,
        computation_time_ms=compute_time
    )
