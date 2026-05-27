from enum import Enum

from pydantic import BaseModel, Field


class AttackType(str, Enum):
    typo = "typo"
    unicode = "unicode"
    subdomain = "subdomain"
    padding = "padding"


class AttackSimulateRequest(BaseModel):
    url: str = Field(..., description="URL base para mutar")
    attack_type: AttackType = Field(..., description="Tipo de ataque léxico a simular")


class AttackSimulateResponse(BaseModel):
    original_url: str
    adversarial_url: str
    attack_type: AttackType
    mutations_applied: list[str]
    version: str
