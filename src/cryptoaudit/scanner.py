"""Read-only AST scanner for a deliberately small set of crypto foot-guns.

The scanner parses source and never imports or executes the target program.
Findings are potential indicators; human review is required.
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
    "CRYPTO003": "Unverified TLS context creation",
    "CRYPTO004": "Python random module import",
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
    """Scan one Python file with AST rules; syntax/read errors are skipped."""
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

    def add(node: ast.AST, rule_id: str, title: str, severity: str,
            description: str, recommendation: str) -> None:
        line_no = getattr(node, "lineno", 1)
        findings.append(Finding(
            rule_id, title, severity, "potential", description, display_path, line_no,
            lines[line_no - 1].strip() if 0 < line_no <= len(lines) else "",
            recommendation,
        ))

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            name = func.attr if isinstance(func, ast.Attribute) else (
                func.id if isinstance(func, ast.Name) else ""
            )
            if name == "md5":
                add(node, "CRYPTO001", "MD5 used", "medium",
                    "MD5 is unsuitable for password hashing and collision-resistant security uses; "
                    "non-security checksums require context review.",
                    "Use Argon2id for passwords and a modern, protocol-appropriate construction "
                    "for security-sensitive hashing.")
            elif name == "sha1":
                add(node, "CRYPTO002", "SHA-1 used", "medium",
                    "SHA-1 is deprecated for collision-resistant security applications; risk "
                    "depends on the protocol and use.",
                    "Use SHA-256 or another currently approved construction where appropriate.")
            elif name == "_create_unverified_context":
                add(node, "CRYPTO003", "Unverified TLS context created", "high",
                    "ssl._create_unverified_context disables normal certificate verification "
                    "when used for a TLS connection.",
                    "Use the default verified TLS context and validate certificates and hostnames.")

        if isinstance(node, ast.Import) and any(alias.name == "random" for alias in node.names):
            add(node, "CRYPTO004", "random module imported", "low",
                "Python's random module is not suitable for cryptographic secrets; the import "
                "alone does not prove security-sensitive use.",
                "Use secrets or an approved cryptographically secure random source for secrets.")
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            add(node, "CRYPTO004", "random module imported", "low",
                "Python's random module is not suitable for cryptographic secrets; the import "
                "alone does not prove security-sensitive use.",
                "Use secrets or an approved cryptographically secure random source for secrets.")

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
