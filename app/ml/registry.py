"""Registro de modelos cargados — placeholder para inferencia real."""

from app.core.constants import DEFAULT_MODEL_NAME

SUPPORTED_MODELS = frozenset({DEFAULT_MODEL_NAME, "random_forest", "logistic_regression"})


def is_model_supported(model_name: str) -> bool:
    return model_name in SUPPORTED_MODELS
