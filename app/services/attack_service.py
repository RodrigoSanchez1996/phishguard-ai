from urllib.parse import urlparse, urlunparse

from app.core.config import settings
from app.core.constants import API_VERSION
from app.schemas.attack import AttackSimulateRequest, AttackSimulateResponse, AttackType


class AttackService:
    def simulate(self, request: AttackSimulateRequest) -> AttackSimulateResponse:
        adversarial_url, mutations = self._apply_attack(request.url, request.attack_type)
        return AttackSimulateResponse(
            original_url=request.url,
            adversarial_url=adversarial_url,
            attack_type=request.attack_type,
            mutations_applied=mutations,
            version=settings.app_version or API_VERSION,
        )

    def _apply_attack(
        self, url: str, attack_type: AttackType
    ) -> tuple[str, list[str]]:
        parsed = urlparse(url.strip())
        host = parsed.netloc or parsed.path.split("/")[0]
        path = parsed.path if parsed.netloc else "/" + "/".join(parsed.path.split("/")[1:])

        mutations: list[str] = []

        if attack_type == AttackType.typo:
            if "o" in host:
                host = host.replace("o", "0", 1)
                mutations.append("homoglyph_o_to_zero")
            else:
                host = f"{host}x"
                mutations.append("insert_random_char")
            adversarial = urlunparse((parsed.scheme or "https", host, path, "", parsed.query, ""))

        elif attack_type == AttackType.unicode:
            host = f"{host}\u200b"
            mutations.append("zero_width_space_in_host")
            adversarial = urlunparse((parsed.scheme or "https", host, path, "", parsed.query, ""))

        elif attack_type == AttackType.subdomain:
            host = f"secure-login.{host}"
            mutations.append("prepended_deceptive_subdomain")
            adversarial = urlunparse((parsed.scheme or "https", host, path, "", parsed.query, ""))

        else:  # padding
            path = f"{path}/{'-' * 8}"
            mutations.append("path_padding")
            adversarial = urlunparse((parsed.scheme or "https", host, path, "", parsed.query, ""))

        return adversarial, mutations
