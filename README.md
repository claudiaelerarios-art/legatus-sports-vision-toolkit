# LEGATUS Sports Vision Toolkit

[![CI](https://github.com/claudiaelerarios-art/legatus-sports-vision-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/claudiaelerarios-art/legatus-sports-vision-toolkit/actions)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-0.1.0-gold)

## Overview

LEGATUS Sports Vision Toolkit is an open-source research and
evaluation toolkit designed to make sports computer vision
more accessible, transparent, and reproducible.

The project provides independent evaluation utilities for
researchers, developers, students, educators, and sports
technology innovators, including those working in
resource-constrained environments.

## Mission

Democratize access to sports computer vision research
through transparent evaluation methods, reproducible
experiments, and accessible computational tools.

## Current Capabilities

- Object detection evaluation metrics.
- Spatial trajectory evaluation.
- Missing observation analysis.
- False presence measurement.
- Reproducible synthetic benchmark scenarios.
- Automated benchmark execution.
- Structured JSON reporting.
- Human-readable benchmark reports.
- Command-line benchmark interface.
- Automated regression and integration testing.

## Installation

Requirements:

- Python 3.10 or later.
- Git.
- pip.

```bash
git clone https://github.com/claudiaelerarios-art/legatus-sports-vision-toolkit.git
cd legatus-sports-vision-toolkit
python -m pip install -e .
```

## Development and Testing

```bash
python -m pip install pytest ruff
python -m ruff check src tests
python -m pytest -q
```

## Research Integrity

The project prioritizes:

- Reproducible experimental procedures.
- Transparent evaluation metrics.
- Explicit treatment of missing observations.
- Honest reporting of uncertainty.
- Independent validation.
- Responsible data acquisition.
- Respect for privacy and intellectual property.

Synthetic benchmark results must not be interpreted
as evidence of real-world tracking accuracy.

## Security and Quality

The repository uses:

- GitHub Actions continuous integration.
- Automated regression testing.
- Ruff static code checks.
- CodeQL security analysis.
- Dependabot dependency monitoring.
- Automated dependency update pull requests.
- Secret scanning and push protection.
- Private vulnerability reporting.

See [SECURITY.md](SECURITY.md) for responsible
vulnerability disclosure.

## Development Roadmap

- [x] Object detection evaluation.
- [x] Spatial trajectory evaluation.
- [x] Synthetic benchmark scenarios.
- [x] Benchmark execution and reporting.
- [x] Automated regression testing.
- [x] Continuous integration.
- [x] Security and dependency monitoring.
- [ ] Expanded occlusion and recovery benchmarks.
- [ ] Player identity continuity evaluation.
- [ ] Camera calibration utilities.
- [ ] Independent real-world dataset validation.
- [ ] Extended multi-sport evaluation.
- [ ] Comprehensive research documentation.

## Open-Source Scope

This toolkit is a research-oriented component of the
broader LEGATUS technology ecosystem.

The public repository does not intentionally distribute
proprietary LEGATUS NEXT production engines, confidential
algorithms, private datasets, credentials, commercial
services, or private model weights.

## Project Status

Version 0.1.0 is the initial research release candidate.

The toolkit is under active development and is not
certified for production deployment.

Real-world performance claims require independent,
documented, and reproducible validation.

## Contributing

Contributions from the international research and
open-source communities are welcome.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution
guidelines and research integrity requirements.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history.

## Maintainer

Claudia Daniela Elera Rios

Founder and Developer — LEGATUS Project

Lima, Peru

## License

Released under the MIT License.

See [LICENSE](LICENSE) for details.

---

**LEGATUS — Making sports intelligence more accessible.**
