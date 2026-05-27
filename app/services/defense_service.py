from urllib.parse import urlparse, urlunparse

from app.core.config import settings
from app.core.constants import API_VERSION
from app.schemas.defense import CanonicalizeRequest, CanonicalizeResponse


class DefenseService:
    def canonicalize(self, request: CanonicalizeRequest) -> CanonicalizeResponse:
        canonical_url, transformations = self._canonicalize_url(request.url)
        return CanonicalizeResponse(
            original_url=request.url,
            canonical_url=canonical_url,
            transformations=transformations,
            version=settings.app_version or API_VERSION,
        )

    def canonicalize_url(self, url: str) -> CanonicalizeResponse:
        canonical_url, transformations = self._canonicalize_url(url)
        return CanonicalizeResponse(
            original_url=url,
            canonical_url=canonical_url,
            transformations=transformations,
            version=settings.app_version or API_VERSION,
        )

    def _canonicalize_url(self, url: str) -> tuple[str, list[str]]:
        transformations: list[str] = []
        normalized = url.strip()

        if normalized != url:
            transformations.append("strip_whitespace")

        parsed = urlparse(normalized)
        if not parsed.scheme:
            normalized = f"https://{normalized}"
            parsed = urlparse(normalized)
            transformations.append("default_https_scheme")

        scheme = parsed.scheme.lower()
        if scheme != parsed.scheme:
            transformations.append("lowercase_scheme")

        netloc = parsed.netloc.lower()
        if netloc != parsed.netloc:
            transformations.append("lowercase_host")

        path = parsed.path.rstrip("/") or "/"
        if path != parsed.path:
            transformations.append("normalize_trailing_slash")

        canonical = urlunparse((scheme, netloc, path, "", parsed.query, ""))
        if not transformations:
            transformations.append("no_op")

        return canonical, transformations
