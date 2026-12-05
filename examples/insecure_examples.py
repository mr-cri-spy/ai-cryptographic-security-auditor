"""Synthetic examples for scanner tests. Never use these patterns in production."""
import hashlib
import random
import ssl
from urllib.request import urlopen


def weak_digest_for_demo(value: str) -> str:
    return hashlib.md5(value.encode()).hexdigest()


def weak_legacy_digest_for_demo(value: str) -> str:
    return hashlib.sha1(value.encode()).hexdigest()


def insecure_tls_demo(url: str):
    context = ssl._create_unverified_context()
    return urlopen(url, context=context)


def predictable_token_demo() -> int:
    return random.randint(100000, 999999)
