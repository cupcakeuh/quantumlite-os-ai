from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional

class AnalysisRequest(BaseModel):
    domain: str = Field(..., description="The domain: cyber, health, or finance")
    features: Dict[str, float] = Field(..., description="Feature map mapping feature name to normalized (0-1) value")

class IntegrationScore(BaseModel):
    fuzzy: float
    ml: float
    prob: float
    gpu: float

class XAIFeatureImpact(BaseModel):
    feature: str
    impact: float
    importance: str

class XAIExplanation(BaseModel):
    decision_reason: str
    confidence_explanation: str
    feature_contributions: List[XAIFeatureImpact]
    module_contributions: Dict[str, float]

class AnalysisResponse(BaseModel):
    decision_score: float
    factors: IntegrationScore
    recommendation: str
    confidence: float
    gpu_acceleration_ms: float
    xai_explanation: Optional[XAIExplanation] = None

class FactorizeRequest(BaseModel):
    target: int

class FactorizeResponse(BaseModel):
    factors: List[int]
    status: str
    computation_time_ms: float
