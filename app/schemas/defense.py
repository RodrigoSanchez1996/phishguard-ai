from pydantic import BaseModel, Field


class CanonicalizeRequest(BaseModel):
    url: str = Field(..., description="URL a canonicalizar")


class CanonicalizeResponse(BaseModel):
    original_url: str
    canonical_url: str
    transformations: list[str]
    version: str
