"""Small, read-only Python source scanner for selected crypto foot-guns.

This is an educational starter ruleset, not a comprehensive security scanner.
It parses source without importing or executing the target code.
"""

from __future__ import annotations

import ast
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    rule_id: str
    title: str
    severity: str
    status: str
    description: str
    file: str
    line: int
    evidence: str
    recommendation: str

    def to_dict(self) -> dict[str, str | int]:
        return asdict(self)


RULES = {
    "CRYPTO001": "MD5 use",
    "CRYPTO002": "SHA-1 use",
    "CRYPTO003": "Disabled TLS certificate verification",
    "CRYPTO004": "Use of Python's random module for security-sensitive work",
}


def _source_files(target: Path) -> Iterable[Path]:
    if target.is_file() and target.suffix == ".py":
        yield target
        return
    if target.is_dir():
        ignored = {".git", ".venv", "venv", "__pycache__", "site-packages", "node_modules"}
        for path in sorted(target.rglob("*.py")):
            if not any(part in ignored for part in path.parts):
                yield path


def scan_file(path: Path, root: Path | None = None) -> list[Finding]:
    """Scan one Python file using AST and conservative text checks."""
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return []

    try:
        tree = ast.parse(source, filename=str(path))
    except SyntaxError:
        return []

    display_path = str(path.relative_to(root)) if root and path.is_relative_to(root) else str(path)
    lines = source.splitlines()
    findings: list[Finding] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            name = func.attr if isinstance(func, ast.Attribute) else (
                func.id if isinstance(func, ast.Name) else ""
            )
            if name == "md5":
                findings.append(Finding(
                    "CRYPTO001", "MD5 used", "medium", "potential",
                    "MD5 is unsuitable for password hashing and collision-resistant security uses. "
                    "Context matters: it may appear in non-security checksums.",
                    display_path, node.lineno, lines[node.lineno - 1].strip(),
                    "For passwords use a dedicated password-hashing scheme such as Argon2id. "
                    "For integrity/security designs, choose a modern construction appropriate "
                    "to the protocol.",
                ))
            elif name == "sha1":
                findings.append(Finding(
                    "CRYPTO002", "SHA-1 used", "medium", "potential",
                    "SHA-1 is deprecated for collision-resistant security applications. "
                    "The risk depends on how it is used.",
                    display_path, node.lineno, lines[node.lineno - 1].strip(),
                    "Use SHA-256 or a suitable modern alternative where a cryptographic hash "
                    "is required; follow the protocol's current guidance.",
                ))
            elif name == "urlopen" and any(
                isinstance(keyword.value, ast.Constant) and keyword.value.value is False
                for keyword in node.keywords if keyword.arg == "context"
            ):
                findings.append(Finding(
                    "CRYPTO003", "Potentially disabled TLS verification", "high", "potential",
                    "A context=False argument may disable normal TLS certificate verification "
                    "in some APIs. Confirm the exact API and call context.",
                    display_path, node.lineno, lines[node.lineno - 1].strip(),
                    "Use the platform's default verified TLS context and validate certificates "
                    "and hostnames.",
                ))

        if isinstance(node, ast.Import):
            if any(alias.name == "random" for alias in node.names):
                findings.append(Finding(
                    "CRYPTO004", "random module imported", "low", "informational",
                    "Python's random module is not suitable for cryptographic secrets. "
                    "This import alone does not prove insecure use.",
                    display_path, node.lineno, lines[node.lineno - 1].strip(),
                    "Use the secrets module or a cryptographically secure random source "
                    "for tokens, keys and security-sensitive values.",
                ))
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            findings.append(Finding(
                "CRYPTO004", "random module imported", "low", "informational",
                "Python's random module is not suitable for cryptographic secrets. "
                "This import alone does not prove insecure use.",
                display_path, node.lineno, lines[node.lineno - 1].strip(),
                "Use the secrets module or a cryptographically secure random source "
                "for tokens, keys and security-sensitive values.",
            ))

    return findings


def scan_path(target: str | Path) -> list[Finding]:
    """Scan a Python file or directory recursively without executing it."""
    root = Path(target).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Scan target does not exist: {root}")
    if not root.is_file() and not root.is_dir():
        raise ValueError("Scan target must be a regular file or directory")
    return [
        finding
        for file_path in _source_files(root)
        for finding in scan_file(file_path, root if root.is_dir() else root.parent)
    ]
