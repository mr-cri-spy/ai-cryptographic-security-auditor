# Six-qubit Grover search with a SHA-256-derived toy target

## Research question

Can we demonstrate Grover's amplitude-amplification principle on a small
search problem whose target is derived from SHA-256, while separating a toy
simulation from claims about real SHA-256 security?

## Experiment setup

- Search register: 6 qubits, representing 2^6 = 64 candidate integers (0–63).
- Toy hash: SHA-256 of the ASCII string `candidate:<integer>`.
- Target width: the first 6 bits of the SHA-256 digest.
- Known candidate: 14.
- Derived target: 1 (six-bit binary value `000001`).
- Marked set after classical enumeration: exactly `{14}`.

The classical enumeration used to construct the toy oracle evaluates all 64
candidates. This gives the simulator the marked index. It is an important
limitation: the experiment does not build a reversible SHA-256 quantum oracle.

## Oracle and diffuser

The state vector starts in an equal superposition of all 64 basis states, each
with amplitude 1/sqrt(64) = 1/8.

The toy phase oracle leaves unmarked amplitudes unchanged and flips the sign of
the marked state's amplitude. In this run, only basis state 14 is marked.

The diffuser reflects each amplitude around the mean amplitude. One Grover
iteration consists of one oracle application followed by one diffuser
application.

For N = 64 states and one marked state, the standard estimate is

`round(pi / (4 * asin(sqrt(1/64))) - 0.5) = 6`

Grover iterations.

## Measurement result

The ideal state-vector simulation produces:

- Probability of measuring the marked state 14: 0.9965856808 (about 99.66%).
- Probability of measuring each one of the 63 unmarked states:
  approximately 0.0000541955 (about 0.00542%).
- Total probability across all 64 outcomes: 1.0.

These are calculated measurement probabilities from the simulated state vector,
not counts from physical hardware or randomized circuit shots.

## Classical comparison

A sequential classical search checks candidates 0 through 14 and finds the
target at candidate 14 after 15 SHA-256 evaluations. Building the simulator's
toy oracle separately requires evaluating all 64 candidates to identify the
marked set.

Do not compare these counts as a measured quantum speedup. The simulator is
given the marked set after classical preprocessing; it does not implement the
cost of a reversible SHA-256 oracle. The point of the exercise is to verify
amplitude amplification on 64 states.

## Critical limitations

- This is a classical state-vector simulation, not a physical quantum-computer run.
- The SHA-256 function is evaluated classically to construct the marked set.
  We have NOT implemented a reversible quantum circuit for SHA-256.
- Six output bits create an intentionally tiny toy target. They do not
  represent the security of 256-bit SHA-256.
- The state-vector simulator uses memory proportional to 2^n amplitudes and
  does not provide quantum speedup.
- No claim is made that this experiment breaks, weakens, or practically attacks
  SHA-256.

## Reproduce in the connected cloud CI

The repository workflow installs the package and development dependencies,
runs pytest, and runs Ruff. The run should be associated with the current
`main` branch. No laptop execution is required.

## Next research steps

1. Validate this six-qubit baseline and preserve its exact outputs.
2. Add a probability-versus-iteration sweep and compare it with the analytical
   Grover probability formula.
3. Add a separately labelled Qiskit circuit for a tiny Boolean oracle, then
   compare its simulator results with this state-vector implementation.
4. Study reversible hash-oracle resource requirements before making any
   extrapolation to full SHA-256.
