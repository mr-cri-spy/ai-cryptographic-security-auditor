import pytest

from cryptoaudit.grover_toy import (
    find_toy_preimages,
    run_sha256_toy_experiment,
    sha256_prefix_bits,
    simulate_grover,
)


def test_sha256_toy_hash_is_deterministic_and_bounded():
    first = sha256_prefix_bits(14, 4)
    second = sha256_prefix_bits(14, 4)
    assert first == second
    assert 0 <= first < 16


def test_known_toy_target_has_expected_preimage():
    target = sha256_prefix_bits(14, 4)
    assert 14 in find_toy_preimages(target, n_qubits=4, output_bits=4)


def test_grover_amplifies_single_marked_state():
    result = simulate_grover(n_qubits=4, marked_states=[14])
    assert result.iterations == 3
    assert result.success_probability > 0.95
    assert 14 in result.most_likely_states


def test_sha256_toy_experiment_runs_end_to_end():
    result = run_sha256_toy_experiment()
    assert result.search_space_size == 16
    assert result.marked_states == (14,)
    assert result.success_probability > 0.95


@pytest.mark.parametrize(
    "kwargs",
    [
        {"n_qubits": 0, "marked_states": [0]},
        {"n_qubits": 2, "marked_states": []},
        {"n_qubits": 2, "marked_states": [4]},
        {"n_qubits": 2, "marked_states": [0], "iterations": -1},
    ],
)
def test_invalid_grover_inputs_are_rejected(kwargs):
    with pytest.raises(ValueError):
        simulate_grover(**kwargs)


def test_optimal_probability_is_valid():
    result = simulate_grover(n_qubits=3, marked_states=[1, 5])
    assert 0.0 <= result.success_probability <= 1.0 + 1e-12
