"""Core object detection evaluation metrics."""

from math import isfinite


def _validate_box(box):
    """Validate a bounding box in XYXY format."""
    if len(box) != 4:
        raise ValueError("A bounding box must contain four coordinates.")

    x1, y1, x2, y2 = map(float, box)

    if not all(isfinite(v) for v in (x1, y1, x2, y2)):
        raise ValueError("Coordinates must be finite.")

    if x2 < x1 or y2 < y1:
        raise ValueError("Invalid bounding box geometry.")

    return x1, y1, x2, y2


def intersection_over_union(box_a, box_b):
    """Calculate IoU between two XYXY bounding boxes."""
    ax1, ay1, ax2, ay2 = _validate_box(box_a)
    bx1, by1, bx2, by2 = _validate_box(box_b)

    width = max(0.0, min(ax2, bx2) - max(ax1, bx1))
    height = max(0.0, min(ay2, by2) - max(ay1, by1))

    intersection = width * height

    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)

    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0.0


def detection_metrics(tp, fp, fn):
    """Calculate precision, recall and F1 from detection counts."""
    for value in (tp, fp, fn):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Detection counts must be integers.")

        if value < 0:
            raise ValueError("Detection counts cannot be negative.")

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    return {
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
    }
