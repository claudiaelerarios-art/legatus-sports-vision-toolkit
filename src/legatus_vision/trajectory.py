"""Independent spatial trajectory evaluation utilities."""

from math import hypot, isfinite, sqrt
from statistics import median


def _validate_point(point):
    """Validate a two-dimensional spatial coordinate."""
    if len(point) != 2:
        raise ValueError("A point must contain two coordinates.")

    x, y = map(float, point)

    if not all(isfinite(v) for v in (x, y)):
        raise ValueError("Coordinates must be finite.")

    return x, y


def point_distance(point_a, point_b):
    """Calculate Euclidean distance between two points."""
    ax, ay = _validate_point(point_a)
    bx, by = _validate_point(point_b)

    return hypot(ax - bx, ay - by)


def trajectory_length(points):
    """Calculate the cumulative length of a trajectory."""
    points = [_validate_point(point) for point in points]

    return sum(
        point_distance(a, b)
        for a, b in zip(points, points[1:], strict=False)
    )


def evaluate_trajectory(reference, predicted, tolerance_px=4.0):
    """Evaluate aligned trajectories with explicit missing observations."""
    tolerance_px = float(tolerance_px)

    if not isfinite(tolerance_px) or tolerance_px < 0:
        raise ValueError("Tolerance must be finite and non-negative.")

    reference = list(reference)
    predicted = list(predicted)

    if len(reference) != len(predicted):
        raise ValueError("Trajectories must have equal lengths.")

    errors = []
    missing = 0
    false_presence = 0
    correct_absence = 0
    reference_count = 0

    for expected, observed in zip(reference, predicted, strict=True):
        if expected is not None:
            expected = _validate_point(expected)

        if observed is not None:
            observed = _validate_point(observed)
        if expected is None:
            if observed is None:
                correct_absence += 1
            else:
                false_presence += 1
            continue

        reference_count += 1

        if observed is None:
            missing += 1
            continue

        errors.append(point_distance(expected, observed))

    matched = len(errors)
    within_tolerance = sum(
        error <= tolerance_px for error in errors
    )

    return {
        "total_frames": len(reference),
        "reference_present": reference_count,
        "matched_observations": matched,
        "missing_observations": missing,
        "false_presence": false_presence,
        "correct_absence": correct_absence,
        "mean_error_px": sum(errors) / matched if matched else None,
        "median_error_px": median(errors) if matched else None,
        "rmse_px": (
            sqrt(sum(error ** 2 for error in errors) / matched)
            if matched else None
        ),
        "max_error_px": max(errors) if matched else None,
        "within_tolerance": within_tolerance,
        "tolerance_px": tolerance_px,
        "coverage": (
            matched / reference_count if reference_count else None
        ),
        "localization_accuracy": (
            within_tolerance / reference_count
            if reference_count else None
        ),
    }
