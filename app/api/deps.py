from functools import lru_cache

from app.services.attack_service import AttackService
from app.services.defense_service import DefenseService
from app.services.predict_service import PredictService


@lru_cache
def get_predict_service() -> PredictService:
    return PredictService()


@lru_cache
def get_defense_service() -> DefenseService:
    return DefenseService()


@lru_cache
def get_attack_service() -> AttackService:
    return AttackService()
