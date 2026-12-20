
"""Human-readable reports for sports vision benchmarks."""

import argparse
import json
from pathlib import Path

from legatus_vision.benchmark import run_benchmark


def format_value(value):
    """Format benchmark metric values."""
    if value is None:
        return "N/A"

    if isinstance(value, bool):
        return str(value)

    if isinstance(value, float):
        return f"{value:.4f}"

    return str(value)


def render_markdown(report):
    """Convert benchmark results into a Markdown report."""
    lines = [
        "# LEGATUS Sports Vision Benchmark",
        "",
        "## Experiment Configuration",
        "",
        f"- Schema version: {report['schema_version']}",
        f"- Dataset type: {report['dataset_type']}",
        f"- Random seed: {report['seed']}",
        f"- Tolerance: {report['tolerance_px']} px",
        f"- Scenarios: {report['scenario_count']}",
        "",
        "## Scenario Results",
        "",
    ]

    for name, scenario in sorted(report["scenarios"].items()):
        title = name.replace("_", " ").title()
        lines.extend([
            f"### {title}",
            "",
            f"Frames: {scenario['frames']}",
            "",
            "| Metric | Value |",
            "| --- | ---: |",
        ])

        for metric, value in sorted(
            scenario["metrics"].items()
        ):
            label = metric.replace("_", " ").title()

            lines.append(
                f"| {label} | {format_value(value)} |"
            )

        lines.append("")

    lines.extend([
        "## Research Limitations",
        "",
        "- Results are based on synthetic scenarios.",
        "- No real-match performance is established.",
        "- No production deployment is authorized.",
        "- Results depend on benchmark configuration.",
        "",
        "## Reproducibility",
        "",
        "Repeat the experiment using the same seed",
        "and tolerance configuration.",
        "",
        "---",
        "",
        "LEGATUS Sports Vision Toolkit",
        "",
    ])

    return "\n".join(lines)


def save_markdown(report, output):
    """Save a Markdown benchmark report."""
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        render_markdown(report),
        encoding="utf-8",
    )

    return path


def main():
    """Generate a human-readable benchmark report."""
    parser = argparse.ArgumentParser(
        description="LEGATUS benchmark report generator"
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=None,
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42,
    )

    parser.add_argument(
        "--tolerance-px",
        type=float,
        default=4.0,
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("reports/benchmark.md"),
    )

    args = parser.parse_args()

    if args.input is not None:
        report = json.loads(
            args.input.read_text(encoding="utf-8")
        )
    else:
        report = run_benchmark(
            seed=args.seed,
            tolerance_px=args.tolerance_px,
        )

    path = save_markdown(report, args.output)

    print("LEGATUS BENCHMARK REPORT")
    print(f"Scenarios: {report['scenario_count']}")
    print(f"Report: {path}")


if __name__ == "__main__":
    main()
