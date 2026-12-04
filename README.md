# AI Cryptographic Security Auditor

An evidence-first research project exploring how small language models can help explain cryptographic security findings when paired with deterministic scanners and trusted references.

**Status:** Early research prototype. Not a production security product and not a substitute for a professional security audit.

## Research question

Can locally developed small language models (initially SHNU-LLM and JEV Genesis) reliably explain known cryptographic and security findings when the findings are produced by deterministic tools?

We will measure this rather than assume model capability.

## Principles

- Deterministic checks produce findings; LLMs provide advisory explanations.
- Every finding should include reproducible evidence.
- Separate confirmed issues, potential issues, informational observations and inconclusive cases.
- No autonomous exploitation, network scanning, code modification or production remediation.
- Start with synthetic/local examples and authorized repositories only.
- Never send source code or secrets to an external model without explicit approval.

## Initial scope

1. Python cryptographic-pattern checks.
2. Structured findings with file and line evidence.
3. A small reviewed benchmark containing secure, insecure and ambiguous examples.
4. Later: SHNU-LLM/JEV Genesis evaluation and post-quantum migration inventory.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m cryptoaudit scan examples
pytest
```

The initial scanner uses the Python standard library and does not execute scanned source code.

## Current limitations

The first ruleset is intentionally narrow and pattern-based. It is not a complete Python security scanner, cannot establish exploitability, and may produce false positives or miss issues. Findings require human review.

## Project structure

- `src/cryptoaudit/`: scanner and command-line interface
- `examples/`: synthetic code fixtures
- `tests/`: regression tests
- `benchmarks/`: benchmark design and labels
- `docs/`: research and architecture notes

## Research status

See [the research plan](docs/RESEARCH_PLAN.md) and [benchmark protocol](benchmarks/README.md).

## Responsible use

Only scan code you own or are explicitly authorized to assess. Do not use this prototype against real banking systems or third-party infrastructure.
