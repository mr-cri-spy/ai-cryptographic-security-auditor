# Cloud execution and development workflow

This repository is designed so contributors do not need to run heavy workloads on a personal laptop.

## Execution environments

- **GitHub Actions:** authoritative CI for the exact committed repository state. The workflow runs on a GitHub-hosted Ubuntu runner, installs the lightweight development dependencies, runs pytest, and checks Ruff.
- **ChatGPT-hosted Python kernel:** suitable for small, isolated experiments, data checks, and CPU-only prototypes. It is temporary and is not a persistent repository checkout.
- **Google Colab or Kaggle:** optional later for experiments that need longer sessions or accelerators. Do not assume a GPU is available, and do not upload private source code, secrets, or model weights without an explicit decision.

## Resource policy

The initial scanner uses the Python standard library and should remain CPU-only. Do not add large ML frameworks, model weights, databases, containers, or paid services to the base installation. SHNU-LLM and JEV Genesis integrations must remain optional and be benchmarked separately.

## Reproducibility

Every result should record the repository commit, Python version, dependency versions, command, and test output. CI results apply to the exact commit tested; kernel experiments must be labelled as temporary experiments.

## Safety

Only use synthetic examples, local fixtures, or repositories for which authorization is explicit. The scanner must not execute target code, perform network scans, exploit systems, or modify scanned files.
