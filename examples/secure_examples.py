"""Synthetic safer examples used as negative controls in the starter benchmark."""

import hashlib
import secrets


def modern_digest_example(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def secure_token_example() -> str:
    return secrets.token_urlsafe(32)
