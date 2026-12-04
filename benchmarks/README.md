# Benchmark protocol

The initial benchmark will contain 50 reviewed, synthetic cases across five groups:

1. RSA/ECC usage and parameter/configuration context.
2. TLS configuration and certificate verification.
3. Python cryptographic and secret-handling patterns.
4. PQC concepts and migration observations.
5. Secure configurations and insufficient-evidence controls.

Each case must have a stable ID, input, expected label, rationale, evidence expectation, reference and reviewer status.

Use both positive and negative examples. Do not score a model as correct merely for flagging every example.

## Evaluation

Evaluate the deterministic scanner separately from each LLM. Give SHNU-LLM and JEV Genesis identical inputs and instructions. Track precision, recall, F1, false negatives, false positives, evidence grounding, severity agreement, latency and repeatability.

With 50 cases, results are an initial engineering baseline, not proof of general security capability.
