# Scanner rules and benchmark baseline

## Scope

The scanner is a read-only Python AST prototype. It parses source files but does not import or
execute them. It currently implements four narrow rules:

| Rule | Pattern | Severity | Interpretation |
|---|---|---:|---|
| CRYPTO001 | Calls named `md5` | Medium | Potentially weak hash use; checksum/cache use may be non-security-sensitive. |
| CRYPTO002 | Calls named `sha1` | Medium | Potentially obsolete collision-resistant hash use; protocol context matters. |
| CRYPTO003 | Calls named `_create_unverified_context` | High | Creates a TLS context without normal certificate verification. |
| CRYPTO004 | Imports from Python's `random` module | Low | Import is informational; only security-sensitive use is a vulnerability. |

Every finding contains a rule ID, severity, potential status, file, line, source-line evidence,
description and recommendation. Findings are not proof of exploitability.

## Ten-case synthetic benchmark

The benchmark in `benchmarks/cases/starter_cases.json` contains ten synthetic examples:
MD5 password hashing, MD5 cache identifier, SHA-1 use, SHA-256 use, suspicious TLS context,
default HTTPS, Python random, Python secrets, RSA inventory and ML-KEM inventory.

The test suite executes all ten snippets against the scanner and checks expected rule presence.
The MD5 cache example is deliberately labelled `needs_context`; the scanner reports a potential
pattern rather than claiming a confirmed vulnerability. PQC inventory cases are not currently
covered by deterministic scanner rules and are expected to produce no finding.

## Limitations

- Name-based AST matching can miss aliases, wrappers, dynamically selected functions and other languages.
- The scanner does not perform data-flow or interprocedural analysis.
- It does not infer whether a hash is used for passwords, signatures, cache keys or checksums.
- TLS detection is intentionally limited to the explicit unverified-context factory.
- Importing `random` alone does not establish that a security-sensitive value is generated.
- No rule currently audits RSA/ECC parameters, AES modes, key storage, certificate chains or PQC migrations.
- Human review is required; absence of findings is not evidence that code is secure.

## Benchmark result policy

The test asserts that each case's expected rule is present when one is specified. This is a
rule-coverage smoke benchmark, not a precision/recall study. Cases with no expected scanner rule
are checked only for successful execution, not broad security correctness. Record actual CI test
counts and commit SHA after GitHub Actions completes; do not infer results from local or simulated runs.
