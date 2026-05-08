import re

DOMAIN_PATTERN = re.compile(
    r"^(?=.{1,253}$)(?!-)(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z]{2,63}$"
)


PRIVATE_HOSTS = {
    "localhost",
}


def validate_domain(domain: str) -> str:
    normalized = domain.strip().lower().rstrip(".")
    if normalized in PRIVATE_HOSTS:
        raise ValueError("Private or local domains are not allowed")
    if not DOMAIN_PATTERN.match(normalized):
        raise ValueError("Invalid domain format")
    return normalized
