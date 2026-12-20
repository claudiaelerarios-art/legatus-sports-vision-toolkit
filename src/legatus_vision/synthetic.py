
"""Reproducible synthetic scenarios for sports vision evaluation."""

from math import isfinite
from random import Random


def generate_trajectory(
    frames=120,
    start=(100.0, 100.0),
    velocity=(3.0, 1.5),
    acceleration=(0.0, 0.0),
):
    """Generate a deterministic two-dimensional trajectory."""
    if not isinstance(frames, int) or frames <= 0:
        raise ValueError("Frames must be a positive integer.")

    x, y = map(float, start)
    vx, vy = map(float, velocity)
    ax, ay = map(float, acceleration)

    if not all(isfinite(v) for v in (x, y, vx, vy, ax, ay)):
        raise ValueError("Trajectory parameters must be finite.")

    return [
        (
            x + vx * t + 0.5 * ax * t**2,
            y + vy * t + 0.5 * ay * t**2,
        )
        for t in range(frames)
    ]


def simulate_observations(
    reference,
    noise_std=0.0,
    missing_rate=0.0,
    false_positive_rate=0.0,
    occlusions=(),
    seed=42,
):
    """Simulate noisy, missing and false-positive observations."""
    reference = list(reference)

    if not isfinite(noise_std) or noise_std < 0:
        raise ValueError("Noise must be finite and non-negative.")

    for rate in (missing_rate, false_positive_rate):
        if not isfinite(rate) or not 0 <= rate <= 1:
            raise ValueError("Rates must be between zero and one.")

    blocked = set()

    for start, end in occlusions:
        if not 0 <= start <= end <= len(reference):
            raise ValueError("Invalid occlusion interval.")

        blocked.update(range(start, end))

    rng = Random(seed)
    predicted = []

    for index, point in enumerate(reference):
        if index in blocked:
            predicted.append(None)
            continue

        if point is None:
            if rng.random() < false_positive_rate:
                predicted.append(
                    (
                        rng.uniform(0, 1920),
                        rng.uniform(0, 1080),
                    )
                )
            else:
                predicted.append(None)
            continue

        if rng.random() < missing_rate:
            predicted.append(None)
            continue

        x, y = map(float, point)

        if not isfinite(x) or not isfinite(y):
            raise ValueError("Reference coordinates must be finite.")

        predicted.append(
            (
                x + rng.gauss(0, noise_std),
                y + rng.gauss(0, noise_std),
            )
        )

    return predicted


def build_benchmark_scenarios(seed=42):
    """Build independent, reproducible evaluation scenarios."""
    reference = generate_trajectory()
    absent_reference = reference.copy()
    absent_reference[40:60] = [None] * 20

    configurations = (
        ("clean", reference, {}),
        ("spatial_noise", reference, {"noise_std": 3.0}),
        ("random_missing", reference, {"missing_rate": 0.2}),
        ("short_occlusion", reference, {"occlusions": ((30, 40),)}),
        ("long_occlusion", reference, {"occlusions": ((30, 70),)}),
        (
            "false_presence",
            absent_reference,
            {"false_positive_rate": 0.5},
        ),
        (
            "combined_challenge",
            absent_reference,
            {
                "noise_std": 4.0,
                "missing_rate": 0.15,
                "false_positive_rate": 0.3,
                "occlusions": ((75, 90),),
            },
        ),
    )

    return {
        name: {
            "reference": list(points),
            "predicted": simulate_observations(
                points,
                seed=seed,
                **options,
            ),
        }
        for name, points, options in configurations
    }
