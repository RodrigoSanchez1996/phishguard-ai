from typing import Any

from pydantic import BaseModel, Field

from app.core.constants import DEFAULT_MODEL_NAME


class PredictRequest(BaseModel):
    url: str = Field(..., description="URL a analizar")
    model_name: str = Field(default=DEFAULT_MODEL_NAME, description="Modelo ML a usar")
    apply_defense: bool = Field(
        default=False,
        description="Aplicar canonicalización defensiva antes de inferir",
    )


class PredictResponse(BaseModel):
    original_url: str
    normalized_url: str
    model_name: str
    prediction: str = Field(..., description="phishing | benign")
    risk_score: float = Field(..., ge=0.0, le=1.0)
    confidence: float = Field(..., ge=0.0, le=1.0)
    features_summary: dict[str, Any]
    defense_applied: bool
    version: str
