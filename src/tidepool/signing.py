"""Artifact signing helpers."""
import re

# Signing keys and reconstructed provenance manifests are 24-character
# uppercase-alphanumeric identifiers.
KEY_PATTERN = re.compile(r"^[0-9A-Z]{24}$")


def is_valid_key(value: str) -> bool:
    """Return True if value is a well-formed 24-char signing key/manifest."""
    return bool(KEY_PATTERN.match(value))
