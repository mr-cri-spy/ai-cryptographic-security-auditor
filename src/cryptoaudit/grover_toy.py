"""Educational state-vector simulation of Grover search over a tiny SHA-256 toy domain.

This is NOT a reversible SHA-256 quantum circuit. The simulator receives the
marked candidate indices from a classical SHA-256 evaluation, then simulates
the Grover oracle and diffuser over a small state vector.
"""
from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class GroverResult:
    """Summary of a simulated Grover search."""

    n_qubits: int
    search_space_size: int
    marked_states: tuple[int, ...]
    iterations: int
    success_probability: float
    amplitudes: tuple[float, ...]

    @property
    def measurement_probabilities(self) -> tuple[float, ...]:
        """Return the ideal probability of measuring each computational basis state."""
        return tuple(amplitude * amplitude for amplitude in self.amplitudes)

    @property
    def most_likely_states(self) -> tuple[int, ...]:
        """Return states with the highest measurement probability."""
        probabilities = self.measurement_probabilities
        maximum = max(probabilities)
        return tuple(
            index
            for index, probability in enumerate(probabilities)
            if math.isclose(
                probability, maximum, rel_tol=1e-12, abs_tol=1e-12
            )
        )


def sha256_prefix_bits(candidate: int, output_bits: int = 6) -> int:
    """Hash the ASCII label for candidate and return its first output_bits.

    The reduced output is only for a toy search space. It is not a replacement
    for SHA-256 and must not be used for security.
    """
    if candidate < 0:
        raise ValueError("candidate must be non-negative")
    if not 1 <= output_bits <= 256:
        raise ValueError("output_bits must be between 1 and 256")

    digest = hashlib.sha256(f"candidate:{candidate}".encode("ascii")).digest()
    byte_count = (output_bits + 7) // 8
    excess_bits = byte_count * 8 - output_bits
    return int.from_bytes(digest[:byte_count], "big") >> excess_bits


def find_toy_preimages(
    target: int, n_qubits: int, output_bits: int = 6
) -> tuple[int, ...]:
    """Classically enumerate matching inputs in the deliberately tiny domain."""
    if n_qubits < 1:
        raise ValueError("n_qubits must be at least 1")
    if not 1 <= output_bits <= 256:
        raise ValueError("output_bits must be between 1 and 256")
    if not 0 <= target < (1 << output_bits):
        raise ValueError("target does not fit in output_bits")
    return tuple(
        candidate
        for candidate in range(1 << n_qubits)
        if sha256_prefix_bits(candidate, output_bits) == target
    )


def classical_bruteforce_search(
    target: int, n_qubits: int, output_bits: int = 6
) -> tuple[int | None, int]:
    """Return the first matching candidate and number of sequential hash calls."""
    if n_qubits < 1:
        raise ValueError("n_qubits must be at least 1")
    if not 1 <= output_bits <= 256:
        raise ValueError("output_bits must be between 1 and 256")
    if not 0 <= target < (1 << output_bits):
        raise ValueError("target does not fit in output_bits")

    for evaluations, candidate in enumerate(range(1 << n_qubits), start=1):
        if sha256_prefix_bits(candidate, output_bits) == target:
            return candidate, evaluations
    return None, 1 << n_qubits


def optimal_grover_iterations(search_space_size: int, solution_count: int) -> int:
    """Return the usual approximate iteration count for 1..N marked states."""
    if search_space_size < 2:
        raise ValueError("search_space_size must be at least 2")
    if not 1 <= solution_count <= search_space_size:
        raise ValueError("solution_count must be between 1 and search_space_size")
    if solution_count == search_space_size:
        return 0
    theta = math.asin(math.sqrt(solution_count / search_space_size))
    return max(0, round(math.pi / (4 * theta) - 0.5))


def simulate_grover(
    n_qubits: int,
    marked_states: tuple[int, ...] | list[int],
    iterations: int | None = None,
) -> GroverResult:
    """Simulate Grover oracle + diffuser using a classical state vector.

    State-vector simulation requires O(2**n_qubits) memory and is intended only
    for small educational examples. It does not provide quantum speedup.
    """
    if n_qubits < 1:
        raise ValueError("n_qubits must be at least 1")

    size = 1 << n_qubits
    marked = tuple(sorted(set(marked_states)))
    if not marked:
        raise ValueError("at least one marked state is required")
    if any(index < 0 or index >= size for index in marked):
        raise ValueError("marked state is outside the search space")

    if iterations is None:
        iterations = optimal_grover_iterations(size, len(marked))
    if iterations < 0:
        raise ValueError("iterations must be non-negative")

    amplitude = 1.0 / math.sqrt(size)
    state = [amplitude] * size
    marked_set = set(marked)

    for _ in range(iterations):
        # Oracle: phase-flip every marked basis state.
        for index in marked_set:
            state[index] = -state[index]

        # Diffuser: reflect every amplitude around the mean amplitude.
        mean = sum(state) / size
        state = [2.0 * mean - value for value in state]

    success_probability = sum(state[index] ** 2 for index in marked)
    return GroverResult(
        n_qubits=n_qubits,
        search_space_size=size,
        marked_states=marked,
        iterations=iterations,
        success_probability=success_probability,
        amplitudes=tuple(state),
    )


def run_sha256_toy_experiment(
    known_candidate: int = 14, n_qubits: int = 6, output_bits: int = 6
) -> GroverResult:
    """Build a six-qubit SHA-256-derived target, enumerate it, then simulate Grover."""
    if n_qubits < 1:
        raise ValueError("n_qubits must be at least 1")
    if not 0 <= known_candidate < (1 << n_qubits):
        raise ValueError("known_candidate must fit in the selected search space")
    target = sha256_prefix_bits(known_candidate, output_bits)
    matches = find_toy_preimages(target, n_qubits, output_bits)
    return simulate_grover(n_qubits, matches)
