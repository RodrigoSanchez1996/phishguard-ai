from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_predict_service
from app.schemas.predict import PredictRequest, PredictResponse
from app.security.url_validation import is_valid_url_shape
from app.services.predict_service import PredictService

router = APIRouter()


@router.post("/predict", response_model=PredictResponse)
def predict(
    request: PredictRequest,
    service: PredictService = Depends(get_predict_service),
) -> PredictResponse:
    if not is_valid_url_shape(request.url):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL con formato inválido",
        )
    return service.predict(request)
