
"""Regression tests for the benchmark runner."""

import json
import subprocess
import sys

import pytest

from legatus_vision.benchmark import run_benchmark, save_report
from legatus_vision.synthetic import build_benchmark_scenarios
from legatus_vision.trajectory import evaluate_trajectory


def test_benchmark_metadata():
    report = run_benchmark()

    assert report["schema_version"] == "1.0"
    assert report["dataset_type"] == "synthetic"
    assert report["seed"] == 42
    assert report["tolerance_px"] == 4.0
    assert report["production_validated"] is False


def test_benchmark_scenario_count():
    report = run_benchmark()

    assert report["scenario_count"] == 7
    assert len(report["scenarios"]) == 7


def test_benchmark_frame_counts():
    report = run_benchmark()

    for scenario in report["scenarios"].values():
        assert scenario["frames"] == 120


def test_benchmark_reproducibility():
    first = run_benchmark(seed=42)
    second = run_benchmark(seed=42)

    assert first == second


def test_benchmark_seed_configuration():
    report = run_benchmark(seed=123)

    assert report["seed"] == 123


def test_benchmark_tolerance_configuration():
    report = run_benchmark(tolerance_px=8.0)

    assert report["tolerance_px"] == 8.0


@pytest.mark.parametrize(
    "tolerance",
    [-1.0, float("nan"), float("inf")],
)
def test_invalid_tolerance(tolerance):
    with pytest.raises(ValueError):
        run_benchmark(tolerance_px=tolerance)


def test_benchmark_metrics_consistency():
    scenarios = build_benchmark_scenarios(seed=42)
    report = run_benchmark(seed=42)

    for name, scenario in scenarios.items():
        expected = evaluate_trajectory(
            scenario["reference"],
            scenario["predicted"],
            tolerance_px=4.0,
        )

        assert report["scenarios"][name]["metrics"] == expected


def test_save_report(tmp_path):
    report = run_benchmark()
    output = tmp_path / "benchmark.json"

    path = save_report(report, output)

    assert path == output
    assert output.is_file()

    loaded = json.loads(
        output.read_text(encoding="utf-8")
    )

    assert loaded == report


def test_save_report_creates_directories(tmp_path):
    output = tmp_path / "reports" / "nested" / "benchmark.json"

    save_report(run_benchmark(), output)

    assert output.is_file()


def test_report_rejects_nonfinite_values(tmp_path):
    output = tmp_path / "invalid.json"

    with pytest.raises(ValueError):
        save_report({"value": float("nan")}, output)


def test_benchmark_cli(tmp_path):
    output = tmp_path / "cli_report.json"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "legatus_vision.benchmark",
            "--seed",
            "42",
            "--tolerance-px",
            "4.0",
            "--output",
            str(output),
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    )

    assert output.is_file()
    assert "Scenarios: 7" in result.stdout

    report = json.loads(
        output.read_text(encoding="utf-8")
    )

    assert report["scenario_count"] == 7
    assert report["production_validated"] is False
