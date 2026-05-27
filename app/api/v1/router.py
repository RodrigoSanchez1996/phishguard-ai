from fastapi import APIRouter

from app.api.v1 import attack, defense, predict

api_router = APIRouter()
api_router.include_router(predict.router, tags=["predict"])
api_router.include_router(defense.router, tags=["defense"])
api_router.include_router(attack.router, tags=["attack"])
