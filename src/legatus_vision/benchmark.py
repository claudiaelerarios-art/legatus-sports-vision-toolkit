
"""Reproducible sports vision benchmark runner."""

import argparse
import json
from pathlib import Path

from legatus_vision.synthetic import build_benchmark_scenarios
from legatus_vision.trajectory import evaluate_trajectory


def run_benchmark(seed=42, tolerance_px=4.0):
    """Evaluate all synthetic benchmark scenarios."""
    scenarios = build_benchmark_scenarios(seed=seed)
    results = {}

    for name, scenario in scenarios.items():
        reference = scenario["reference"]
        predicted = scenario["predicted"]

        metrics = evaluate_trajectory(
            reference,
            predicted,
            tolerance_px=tolerance_px,
        )

        results[name] = {
            "frames": len(reference),
            "metrics": metrics,
        }

    return {
        "benchmark": "LEGATUS Sports Vision Toolkit",
        "schema_version": "1.0",
        "dataset_type": "synthetic",
        "seed": seed,
        "tolerance_px": tolerance_px,
        "scenario_count": len(results),
        "production_validated": False,
        "scenarios": results,
    }


def save_report(report, output):
    """Save benchmark results as a JSON report."""
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        json.dumps(
            report,
            indent=2,
            sort_keys=True,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    return path


def main():
    """Execute the benchmark from the command line."""
    parser = argparse.ArgumentParser(
        description="LEGATUS synthetic sports vision benchmark"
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
        default=Path("reports/benchmark.json"),
    )

    args = parser.parse_args()

    report = run_benchmark(
        seed=args.seed,
        tolerance_px=args.tolerance_px,
    )

    path = save_report(report, args.output)

    print("LEGATUS SPORTS VISION BENCHMARK")
    print(f"Scenarios: {report['scenario_count']}")
    print(f"Seed: {args.seed}")
    print(f"Tolerance: {args.tolerance_px} px")
    print(f"Report: {path}")
    print("Production validated: False")


if __name__ == "__main__":
    main()
