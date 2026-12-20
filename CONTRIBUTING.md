# Contributing to LEGATUS Sports Vision Toolkit

Thank you for your interest in contributing to this open-source research initiative.

## Our Mission

We aim to make sports computer vision research accessible, reliable, transparent, and reproducible.

## Areas of Contribution

- Object detection evaluation.
- Ball and player trajectory analysis.
- Synthetic benchmark scenarios.
- Occlusion and missing observation evaluation.
- Reproducible research methodologies.
- Automated testing and documentation.
- Computational efficiency and accessibility.

## Development Setup

```bash
git clone https://github.com/claudiaelerarios-art/legatus-sports-vision-toolkit.git
cd legatus-sports-vision-toolkit
python -m pip install -e ".[dev]"
```

## Quality Requirements

Before submitting a contribution, run:

```bash
python -m ruff check src tests
python -m pytest
```

All contributions should:

- Include appropriate regression tests.
- Preserve reproducibility.
- Document assumptions and limitations.
- Avoid unsupported performance claims.
- Respect data privacy and intellectual property.
- Maintain compatibility with supported Python versions.

## Pull Requests

1. Fork the repository.
2. Create a dedicated development branch.
3. Implement and test your changes.
4. Submit a pull request describing the changes and supporting evidence.

## Research Integrity

Never fabricate benchmark results or conceal failed experiments.

Use authorized datasets and clearly distinguish synthetic validation from real-world validation.

## Project Scope

This repository contains independent open-source research tools.

Proprietary LEGATUS systems, private datasets, credentials, and confidential infrastructure are outside the scope of this repository.

## License

Contributions are accepted under the MIT License.

Thank you for helping advance accessible sports computer vision research.
