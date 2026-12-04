# Grover search with a SHA-256-derived toy target

## Research question

Can we demonstrate Grover's amplitude-amplification principle on a tiny search
problem whose target is derived from SHA-256, while clearly separating a toy
simulation from claims about real SHA-256 security?

## Experiment

The starter experiment uses a 4-qubit search space (16 candidate integers).
For each candidate, it computes SHA-256 over the ASCII string
`candidate:<integer>`, then keeps only the first 4 digest bits. A target is
chosen from candidate 14, and the matching candidates are enumerated.

The simulator initializes a uniform state vector, applies a phase oracle to
the marked indices, and applies the diffuser by reflecting amplitudes around
their mean. For the one-solution, 16-state example, the standard iteration
estimate is 3; the ideal state-vector simulation should place over 95% of the
measurement probability on the marked state.

## Critical limitations

- This is a classical state-vector simulation of Grover's algorithm, not a
  physical quantum-computer run.
- The SHA-256 function is evaluated classically to construct the marked set.
  We have NOT implemented a reversible quantum circuit for SHA-256.
- Four output bits create an intentionally tiny toy problem. They do not
  represent the security of 256-bit SHA-256.
- The state-vector simulator uses memory proportional to the number of basis
  states, so it is only suitable for small demonstrations.
- No claim is made that this experiment breaks, weakens, or practically attacks
  SHA-256.

## Reproduce

Install the development extras and run:

```bash
python -m pip install -e ".[dev]"
pytest -q
```

The end-to-end experiment can be called from Python:

```python
from cryptoaudit.grover_toy import run_sha256_toy_experiment

result = run_sha256_toy_experiment()
print(result.marked_states)
print(result.iterations)
print(result.success_probability)
```

## Next research steps

1. Add a transparent classical brute-force baseline over the same 16 candidates.
2. Compare measured success probability across iteration counts, not just the
   recommended iteration count.
3. Add a separately labelled Qiskit circuit experiment for a tiny Boolean
   oracle, then validate simulator results against the state-vector baseline.
4. Only after those checks, investigate what a reversible hash oracle would
   require. Do not extrapolate toy circuit costs directly to full SHA-256.
