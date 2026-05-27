from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = Field(..., examples=["ok"])
    version: str
    service: str


class RootResponse(BaseModel):
    message: str
    version: str
    docs_url: str
