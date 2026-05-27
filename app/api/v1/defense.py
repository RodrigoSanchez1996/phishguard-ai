from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_defense_service
from app.schemas.defense import CanonicalizeRequest, CanonicalizeResponse
from app.security.url_validation import is_valid_url_shape
from app.services.defense_service import DefenseService

router = APIRouter()


@router.post("/defense/canonicalize", response_model=CanonicalizeResponse)
def canonicalize(
    request: CanonicalizeRequest,
    service: DefenseService = Depends(get_defense_service),
) -> CanonicalizeResponse:
    if not is_valid_url_shape(request.url):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL con formato inválido",
        )
    return service.canonicalize(request)
