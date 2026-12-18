# OSS Maintainer Toolkit

Small, dependency-free tools and practical templates for healthier open-source projects.

[![Tests](https://github.com/averma6508/oss-maintainer-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/averma6508/oss-maintainer-toolkit/actions/workflows/tests.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

## Why this exists

Maintainers often have to reconstruct the same project-health checklist from scratch. This repository provides a tiny local audit command and reusable contributor-care templates, with no network calls, tokens, or runtime dependencies.

It checks whether common project documents and contribution workflows are present. It does **not** judge project quality, measure adoption, or determine eligibility for any grant, service, or program. Be accurate about your project and its community; no checklist can guarantee approval.

## Quick start

Requires Python 3.10 or newer. From a checkout of this repository:

```bash
python -m oss_maintainer_toolkit /path/to/your/project
```

Emit machine-readable JSON:

```bash
python -m oss_maintainer_toolkit /path/to/your/project --json
```

Run the toolkit's tests:

```bash
python -m unittest discover -s tests -v
```

The command exits `0` when every check passes and `1` when one or more files are missing. It prints each check and a summary; JSON output is suitable for scripts and CI.

## What it checks

- README, license, contribution and community-health documentation
- Security reporting and support guidance
- Bug/feature issue forms and a pull-request template
- A GitHub Actions test workflow

The complete list is in [`oss_maintainer_toolkit/audit.py`](oss_maintainer_toolkit/audit.py). Checks are intentionally transparent and presence-only: adapt the checklist to your project instead of treating it as a score.

## Included templates

- [`CONTRIBUTING.md`](CONTRIBUTING.md) and [pull request template](.github/PULL_REQUEST_TEMPLATE.md)
- [Code of Conduct](CODE_OF_CONDUCT.md), [security policy](SECURITY.md), and [support guide](SUPPORT.md)
- Structured [bug](.github/ISSUE_TEMPLATE/bug_report.yml) and [feature request](.github/ISSUE_TEMPLATE/feature_request.yml) forms
- A dependency-free [CI workflow](.github/workflows/tests.yml)
- A practical [maintainer checklist](docs/maintainer-checklist.md)

Templates are starting points, not a substitute for project-specific policies. Review and adapt them before using them in another repository.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Please keep the tool dependency-free and its checks explicit, local, and easy to test.

## Project status

This is an early, community-oriented project. Features should be driven by real maintainer needs, clear documentation, and reviewable changes. No usage, adoption, or impact claims are made here.

## License

MIT. See [LICENSE](LICENSE).
