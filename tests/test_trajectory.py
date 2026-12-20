"""Automated tests for spatial trajectory evaluation."""

import pytest

from legatus_vision.trajectory import (
    evaluate_trajectory,
    point_distance,
    trajectory_length,
)


def test_point_distance():
    assert point_distance((0, 0), (3, 4)) == 5.0


def test_identical_points():
    assert point_distance((5, 5), (5, 5)) == 0.0


def test_distance_symmetry():
    assert point_distance((1, 2), (4, 6)) == point_distance(
        (4, 6), (1, 2)
    )


def test_trajectory_length():
    points = [(0, 0), (3, 4), (6, 8)]
    assert trajectory_length(points) == 10.0


def test_empty_trajectory_length():
    assert trajectory_length([]) == 0.0


def test_single_point_trajectory():
    assert trajectory_length([(1, 2)]) == 0.0


def test_perfect_tracking():
    points = [(0, 0), (5, 5), (10, 10)]
    result = evaluate_trajectory(points, points)

    assert result["coverage"] == 1.0
    assert result["localization_accuracy"] == 1.0
    assert result["mean_error_px"] == 0.0
    assert result["rmse_px"] == 0.0


def test_missing_observation():
    result = evaluate_trajectory(
        [(0, 0), (5, 5)],
        [(0, 0), None],
    )

    assert result["missing_observations"] == 1
    assert result["coverage"] == 0.5
    assert result["localization_accuracy"] == 0.5


def test_false_presence():
    result = evaluate_trajectory(
        [None],
        [(5, 5)],
    )

    assert result["false_presence"] == 1
    assert result["coverage"] is None


def test_correct_absence():
    result = evaluate_trajectory([None], [None])

    assert result["correct_absence"] == 1
    assert result["false_presence"] == 0


def test_outside_tolerance():
    result = evaluate_trajectory(
        [(0, 0)],
        [(10, 0)],
        tolerance_px=4,
    )

    assert result["coverage"] == 1.0
    assert result["localization_accuracy"] == 0.0
    assert result["mean_error_px"] == 10.0


def test_exact_tolerance_boundary():
    result = evaluate_trajectory(
        [(0, 0)],
        [(4, 0)],
        tolerance_px=4,
    )

    assert result["within_tolerance"] == 1
    assert result["localization_accuracy"] == 1.0


def test_error_statistics():
    result = evaluate_trajectory(
        [(0, 0), (0, 0)],
        [(3, 0), (4, 0)],
    )

    assert result["mean_error_px"] == 3.5
    assert result["median_error_px"] == 3.5
    assert result["rmse_px"] == pytest.approx(3.535533906)
    assert result["max_error_px"] == 4.0


def test_all_observations_missing():
    result = evaluate_trajectory(
        [(0, 0), (5, 5)],
        [None, None],
    )

    assert result["coverage"] == 0.0
    assert result["missing_observations"] == 2
    assert result["mean_error_px"] is None


def test_empty_evaluation():
    result = evaluate_trajectory([], [])

    assert result["total_frames"] == 0
    assert result["coverage"] is None
    assert result["rmse_px"] is None


def test_mismatched_lengths():
    with pytest.raises(ValueError):
        evaluate_trajectory([(0, 0)], [])


@pytest.mark.parametrize(
    "tolerance",
    [-1, float("nan"), float("inf")],
)
def test_invalid_tolerance(tolerance):
    with pytest.raises(ValueError):
        evaluate_trajectory([], [], tolerance)


@pytest.mark.parametrize(
    "point",
    [
        (1,),
        (1, 2, 3),
        (float("nan"), 0),
        (0, float("inf")),
    ],
)
def test_invalid_coordinates(point):
    with pytest.raises(ValueError):
        point_distance(point, (0, 0))
