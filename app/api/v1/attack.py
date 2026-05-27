from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_attack_service
from app.schemas.attack import AttackSimulateRequest, AttackSimulateResponse
from app.security.url_validation import is_valid_url_shape
from app.services.attack_service import AttackService

router = APIRouter()


@router.post("/attack/simulate", response_model=AttackSimulateResponse)
def simulate_attack(
    request: AttackSimulateRequest,
    service: AttackService = Depends(get_attack_service),
) -> AttackSimulateResponse:
    if not is_valid_url_shape(request.url):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL con formato inválido",
        )
    return service.simulate(request)
