from urllib.parse import urlparse


def is_valid_url_shape(url: str) -> bool:
    """Validación mínima de forma; reglas estrictas vendrán después."""
    stripped = url.strip()
    if not stripped or " " in stripped:
        return False
    parsed = urlparse(stripped if "://" in stripped else f"https://{stripped}")
    return bool(parsed.netloc or parsed.path)
