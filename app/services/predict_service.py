from urllib.parse import urlparse

from app.core.config import settings
from app.core.constants import API_VERSION, DEFAULT_MODEL_NAME
from app.schemas.predict import PredictRequest, PredictResponse
from app.services.defense_service import DefenseService


class PredictService:
    def __init__(self) -> None:
        self._defense = DefenseService()

    def predict(self, request: PredictRequest) -> PredictResponse:
        normalized = request.url.strip().lower()
        if request.apply_defense:
            canonical = self._defense.canonicalize_url(request.url)
            normalized = canonical.canonical_url

        parsed = urlparse(normalized)
        if not parsed.scheme:
            normalized = f"https://{normalized}"
            parsed = urlparse(normalized)

        hostname = parsed.hostname or ""
        labels = hostname.split(".") if hostname else []
        subdomain_count = max(0, len(labels) - 2)

        return PredictResponse(
            original_url=request.url,
            normalized_url=normalized,
            model_name=request.model_name or DEFAULT_MODEL_NAME,
            prediction="benign",
            risk_score=0.12,
            confidence=0.87,
            features_summary={
                "url_length": len(normalized),
                "has_ip": False,
                "subdomain_count": subdomain_count,
                "suspicious_tld": False,
                "mock": True,
            },
            defense_applied=request.apply_defense,
            version=settings.app_version or API_VERSION,
        )
