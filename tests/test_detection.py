"""Unit tests for object detection evaluation metrics."""

import pytest

from legatus_vision.detection import (
    detection_metrics,
    intersection_over_union,
)


def test_iou_identical_boxes():
    box = [0, 0, 10, 10]
    assert intersection_over_union(box, box) == 1.0


def test_iou_disjoint_boxes():
    assert intersection_over_union(
        [0, 0, 10, 10],
        [20, 20, 30, 30],
    ) == 0.0


def test_iou_partial_overlap():
    result = intersection_over_union(
        [0, 0, 10, 10],
        [5, 5, 15, 15],
    )
    assert result == pytest.approx(25 / 175)


def test_iou_contained_box():
    result = intersection_over_union(
        [0, 0, 10, 10],
        [2, 2, 4, 4],
    )
    assert result == pytest.approx(0.04)


def test_iou_symmetry():
    a = [0, 0, 10, 10]
    b = [3, 3, 12, 12]

    assert intersection_over_union(a, b) == pytest.approx(
        intersection_over_union(b, a)
    )


def test_iou_zero_area():
    assert intersection_over_union(
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ) == 0.0


@pytest.mark.parametrize(
    "box",
    [
        [10, 0, 0, 10],
        [0, 10, 10, 0],
        [0, 0, float("nan"), 10],
        [0, 0, float("inf"), 10],
        [0, 0, 10],
    ],
)
def test_invalid_bounding_boxes(box):
    with pytest.raises(ValueError):
        intersection_over_union(box, [0, 0, 10, 10])


def test_perfect_detection():
    result = detection_metrics(10, 0, 0)

    assert result["precision"] == 1.0
    assert result["recall"] == 1.0
    assert result["f1_score"] == 1.0


def test_imperfect_detection():
    result = detection_metrics(8, 2, 4)

    assert result["precision"] == pytest.approx(0.8)
    assert result["recall"] == pytest.approx(8 / 12)
    assert result["f1_score"] == pytest.approx(16 / 22)


def test_empty_detection():
    result = detection_metrics(0, 0, 0)

    assert result["precision"] == 0.0
    assert result["recall"] == 0.0
    assert result["f1_score"] == 0.0


@pytest.mark.parametrize(
    "counts",
    [
        (-1, 0, 0),
        (0, -1, 0),
        (0, 0, -1),
    ],
)
def test_negative_counts(counts):
    with pytest.raises(ValueError):
        detection_metrics(*counts)


@pytest.mark.parametrize(
    "counts",
    [
        (1.5, 0, 0),
        (True, 0, 0),
        ("1", 0, 0),
    ],
)
def test_invalid_count_types(counts):
    with pytest.raises(TypeError):
        detection_metrics(*counts)
