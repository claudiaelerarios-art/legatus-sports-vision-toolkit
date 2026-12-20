
"""Regression tests for benchmark report generation."""

import subprocess
import sys

import pytest

from legatus_vision.benchmark import run_benchmark, save_report
from legatus_vision.reporting import (
    format_value,
    render_markdown,
    save_markdown,
)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "N/A"),
        (True, "True"),
        (False, "False"),
        (10, "10"),
        (0.123456, "0.1235"),
        (0.0, "0.0000"),
        ("synthetic", "synthetic"),
    ],
)
def test_format_value(value, expected):
    assert format_value(value) == expected


def test_report_title():
    content = render_markdown(run_benchmark())

    assert content.startswith(
        "# LEGATUS Sports Vision Benchmark"
    )


def test_report_configuration():
    content = render_markdown(
        run_benchmark(seed=123, tolerance_px=8.0)
    )

    assert "Random seed: 123" in content
    assert "Tolerance: 8.0 px" in content
    assert "Dataset type: synthetic" in content
    assert "Scenarios: 7" in content


def test_report_scenario_coverage():
    report = run_benchmark()
    content = render_markdown(report)

    for name in report["scenarios"]:
        title = name.replace("_", " ").title()

        assert f"### {title}" in content


def test_report_metric_coverage():
    report = run_benchmark()
    content = render_markdown(report)

    for scenario in report["scenarios"].values():
        for metric, value in scenario["metrics"].items():
            label = metric.replace("_", " ").title()

            assert (
                f"| {label} | {format_value(value)} |"
                in content
            )


def test_report_research_limitations():
    content = render_markdown(run_benchmark())

    assert "## Research Limitations" in content
    assert "No real-match performance is established." in content
    assert "No production deployment is authorized." in content


def test_report_reproducibility():
    first = render_markdown(run_benchmark(seed=42))
    second = render_markdown(run_benchmark(seed=42))

    assert first == second


def test_save_markdown(tmp_path):
    report = run_benchmark()
    output = tmp_path / "benchmark.md"

    path = save_markdown(report, output)

    assert path == output
    assert output.is_file()

    assert output.read_text(
        encoding="utf-8"
    ) == render_markdown(report)


def test_save_markdown_nested_directories(tmp_path):
    output = tmp_path / "reports" / "nested" / "benchmark.md"

    save_markdown(run_benchmark(), output)

    assert output.is_file()


def test_reporting_cli(tmp_path):
    output = tmp_path / "report.md"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "legatus_vision.reporting",
            "--seed",
            "42",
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

    assert output.read_text(
        encoding="utf-8"
    ) == render_markdown(run_benchmark())


def test_reporting_cli_json_input(tmp_path):
    report = run_benchmark(seed=123)
    source = tmp_path / "benchmark.json"
    output = tmp_path / "benchmark.md"

    save_report(report, source)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "legatus_vision.reporting",
            "--input",
            str(source),
            "--output",
            str(output),
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    )

    assert output.is_file()

    assert output.read_text(
        encoding="utf-8"
    ) == render_markdown(report)
