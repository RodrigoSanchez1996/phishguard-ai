from functools import lru_cache

import redis
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from app.core.config import settings


@lru_cache
def get_db_engine() -> Engine:
    """Motor SQLAlchemy; conexión real se usará en etapas posteriores."""
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        echo=settings.debug,
    )


@lru_cache
def get_redis_client() -> redis.Redis:
    """Cliente Redis; operaciones de caché/cola en etapas posteriores."""
    return redis.from_url(settings.redis_url, decode_responses=True)


def check_postgres_connection() -> bool:
    try:
        engine = get_db_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


def check_redis_connection() -> bool:
    try:
        return bool(get_redis_client().ping())
    except Exception:
        return False
