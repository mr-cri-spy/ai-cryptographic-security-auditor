# Research plan

## Research question

Can locally developed small language models provide useful, evidence-grounded explanations of cryptographic security findings when paired with deterministic static checks?

## Hypothesis

A small model may add value in summarization and explanation, but its classification reliability and grounding must be measured. Deterministic tools remain the source of scanner findings.

## Phases

1. Build and test a narrow, read-only Python scanner.
2. Review and label 10 initial cases, then expand to 50.
3. Establish SHNU-LLM and JEV Genesis inference baselines.
4. Evaluate both models under identical conditions.
5. Add curated NIST and OWASP references with provenance.
6. Prototype cryptographic inventory and PQC migration observations.
7. Publish an evaluation report with limitations and reproducible artifacts.

## Safety boundaries

- Only local, synthetic or explicitly authorized code.
- No target-code execution, network scanning, exploitation or automated remediation.
- No secrets or private source code sent to external services without explicit approval.
- Human review required for all findings and recommendations.

## First milestone

Run the starter scanner and tests. Review each rule's behavior and false-positive potential before expanding coverage.
