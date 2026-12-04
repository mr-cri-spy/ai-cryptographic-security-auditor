import pytest

from cryptoaudit.grover_toy import (
    classical_bruteforce_search,
    find_toy_preimages,
    run_sha256_toy_experiment,
    sha256_prefix_bits,
    simulate_grover,
)


def test_sha256_toy_hash_is_deterministic_and_bounded():
    first = sha256_prefix_bits(14, 6)
    second = sha256_prefix_bits(14, 6)
    assert first == second
    assert 0 <= first < 64


def test_known_toy_target_has_expected_preimage():
    target = sha256_prefix_bits(14, 6)
    assert find_toy_preimages(target, n_qubits=6, output_bits=6) == (14,)


def test_classical_baseline_finds_candidate_with_fifteen_hash_calls():
    target = sha256_prefix_bits(14, 6)
    candidate, evaluations = classical_bruteforce_search(target, 6, 6)
    assert candidate == 14
    assert evaluations == 15


def test_grover_amplifies_single_marked_state_in_six_qubits():
    result = simulate_grover(n_qubits=6, marked_states=[14])
    assert result.search_space_size == 64
    assert result.iterations == 6
    assert result.success_probability == pytest.approx(0.9965856807867991)
    assert result.most_likely_states == (14,)
    assert len(result.measurement_probabilities) == 64
    assert sum(result.measurement_probabilities) == pytest.approx(1.0)


def test_sha256_toy_experiment_runs_end_to_end():
    result = run_sha256_toy_experiment()
    assert result.n_qubits == 6
    assert result.search_space_size == 64
    assert result.marked_states == (14,)
    assert result.iterations == 6
    assert result.success_probability > 0.996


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


@pytest.mark.parametrize("output_bits", [0, 257])
def test_invalid_output_width_is_rejected(output_bits):
    with pytest.raises(ValueError):
        sha256_prefix_bits(14, output_bits)


def test_invalid_preimage_search_parameters_are_rejected():
    with pytest.raises(ValueError):
        find_toy_preimages(0, n_qubits=6, output_bits=0)
