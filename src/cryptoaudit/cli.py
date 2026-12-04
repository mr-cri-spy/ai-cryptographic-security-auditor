"""Command-line interface for the research scanner."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from cryptoaudit.scanner import scan_path


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="cryptoaudit",
        description="Read-only starter scanner for selected Python cryptographic patterns.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    scan_parser = subparsers.add_parser("scan", help="Scan a Python file or directory")
    scan_parser.add_argument("target", type=Path, help="Authorized local file or directory")
    scan_parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()

    findings = scan_path(args.target)
    if args.format == "json":
        print(json.dumps([item.to_dict() for item in findings], indent=2))
        return

    if not findings:
        print("No findings from the current limited ruleset.")
        return
    for item in findings:
        print(f"[{item.severity.upper()}] {item.rule_id} {item.title}")
        print(f"  {item.file}:{item.line}")
        print(f"  Evidence: {item.evidence}")
        print(f"  Status: {item.status}")
        print(f"  {item.description}")
        print(f"  Recommendation: {item.recommendation}\n")


if __name__ == "__main__":
    main()
