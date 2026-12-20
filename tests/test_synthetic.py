
"""Regression tests for reproducible synthetic benchmarks."""

import pytest

from legatus_vision.synthetic import (
    build_benchmark_scenarios,
    generate_trajectory,
    simulate_observations,
)


def test_linear_trajectory():
    points = generate_trajectory(
        frames=3,
        start=(0, 0),
        velocity=(2, 3),
    )

    assert points == [
        (0, 0),
        (2, 3),
        (4, 6),
    ]


def test_accelerated_trajectory():
    points = generate_trajectory(
        frames=3,
        start=(0, 0),
        velocity=(0, 0),
        acceleration=(2, 4),
    )

    assert points == [
        (0, 0),
        (1, 2),
        (4, 8),
    ]


@pytest.mark.parametrize("frames", [0, -1, 1.5])
def test_invalid_frame_count(frames):
    with pytest.raises(ValueError):
        generate_trajectory(frames=frames)


def test_invalid_coordinates():
    with pytest.raises(ValueError):
        generate_trajectory(start=(float("nan"), 0))


def test_clean_observations():
    reference = generate_trajectory(frames=20)

    assert simulate_observations(reference) == reference


def test_complete_missing_observations():
    reference = generate_trajectory(frames=20)

    predicted = simulate_observations(
        reference,
        missing_rate=1.0,
    )

    assert predicted == [None] * 20


def test_occlusion_interval():
    reference = generate_trajectory(frames=20)

    predicted = simulate_observations(
        reference,
        occlusions=((5, 10),),
    )

    assert predicted[:5] == reference[:5]
    assert predicted[5:10] == [None] * 5
    assert predicted[10:] == reference[10:]


def test_false_positive_generation():
    reference = [None] * 20

    predicted = simulate_observations(
        reference,
        false_positive_rate=1.0,
    )

    assert all(point is not None for point in predicted)

    for x, y in predicted:
        assert 0 <= x <= 1920
        assert 0 <= y <= 1080


def test_correct_absence():
    reference = [None] * 20

    assert simulate_observations(reference) == reference


def test_seed_reproducibility():
    reference = generate_trajectory(frames=100)

    first = simulate_observations(
        reference,
        noise_std=3.0,
        missing_rate=0.2,
        seed=42,
    )

    second = simulate_observations(
        reference,
        noise_std=3.0,
        missing_rate=0.2,
        seed=42,
    )

    assert first == second


def test_different_seeds():
    reference = generate_trajectory(frames=100)

    first = simulate_observations(
        reference,
        noise_std=3.0,
        seed=42,
    )

    second = simulate_observations(
        reference,
        noise_std=3.0,
        seed=43,
    )

    assert first != second


@pytest.mark.parametrize("rate", [-0.1, 1.1, float("nan")])
def test_invalid_missing_rate(rate):
    with pytest.raises(ValueError):
        simulate_observations(
            [(0, 0)],
            missing_rate=rate,
        )


def test_invalid_noise():
    with pytest.raises(ValueError):
        simulate_observations(
            [(0, 0)],
            noise_std=-1.0,
        )


def test_invalid_occlusion():
    with pytest.raises(ValueError):
        simulate_observations(
            [(0, 0)],
            occlusions=((0, 10),),
        )


def test_benchmark_scenario_names():
    scenarios = build_benchmark_scenarios()

    assert set(scenarios) == {
        "clean",
        "spatial_noise",
        "random_missing",
        "short_occlusion",
        "long_occlusion",
        "false_presence",
        "combined_challenge",
    }


def test_benchmark_alignment():
    scenarios = build_benchmark_scenarios()

    for scenario in scenarios.values():
        assert len(scenario["reference"]) == 120
        assert len(scenario["predicted"]) == 120


def test_benchmark_reproducibility():
    assert build_benchmark_scenarios(
        seed=42
    ) == build_benchmark_scenarios(seed=42)


def test_benchmark_independence():
    scenarios = build_benchmark_scenarios()

    scenarios["clean"]["reference"][0] = None

    assert scenarios["spatial_noise"]["reference"][0] is not None
