"""Synthetic examples for scanner development. Never use these patterns in production."""

import hashlib
import random
from urllib.request import urlopen


def weak_digest_for_demo(value: str) -> str:
    # Deliberately insecure example: MD5 is not a password-hashing scheme.
    return hashlib.md5(value.encode()).hexdigest()


def weak_legacy_digest_for_demo(value: str) -> str:
    # Deliberately insecure in collision-sensitive security contexts.
    return hashlib.sha1(value.encode()).hexdigest()


def insecure_tls_demo(url: str):
    # Synthetic fixture. Do not copy into real applications.
    return urlopen(url, context=False)


def predictable_token_demo() -> int:
    # random is not appropriate for secrets or authentication tokens.
    return random.randint(100000, 999999)
