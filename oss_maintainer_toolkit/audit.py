"""Transparent checks for common open-source repository essentials."""

from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    """The result and suggested next step for one repository file."""

    path: str
    present: bool
    category: str
    priority: str
    recommendation: str


_CHECKS = (
    ("README.md", "Project basics", "P1", "Explain what the project does, how to try it, and its current status."),
    ("LICENSE", "Project basics", "P1", "Choose and add a license that matches the project's goals."),
    ("SECURITY.md", "Safety", "P1", "Document a private, responsible way to report security issues."),
    ("CONTRIBUTING.md", "Contributor experience", "P2", "Explain how people can propose, test, and contribute changes."),
    ("CODE_OF_CONDUCT.md", "Contributor experience", "P2", "Set clear expectations for respectful participation."),
    ("SUPPORT.md", "Contributor experience", "P3", "Tell users where to ask for help and what support to expect."),
    (".github/ISSUE_TEMPLATE/bug_report.yml", "Contributor experience", "P2", "Add a focused bug form that requests reproducible steps."),
    (".github/ISSUE_TEMPLATE/feature_request.yml", "Contributor experience", "P3", "Add a feature form that asks what user problem needs solving."),
    (".github/PULL_REQUEST_TEMPLATE.md", "Contributor experience", "P3", "Give contributors a concise checklist for pull requests."),
    (".github/workflows/tests.yml", "Automation", "P2", "Run the project's tests automatically for proposed changes."),
)

REQUIRED_FILES = tuple(check[0] for check in _CHECKS)


def audit_repository(root: Path) -> list[Check]:
    """Check for baseline documentation and workflows under ``root``.

    Only file paths are inspected; file contents are never read. This does not
    assess policy quality or project eligibility. The root must already exist.
    """
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    return [
        Check(
            path=path,
            present=(root / path).is_file(),
            category=category,
            priority=priority,
            recommendation=recommendation,
        )
        for path, category, priority, recommendation in _CHECKS
    ]


def results_as_dict(checks: list[Check]) -> dict[str, object]:
    """Convert audit results to a stable, JSON-serializable shape."""
    passed = sum(check.present for check in checks)
    missing = [asdict(check) for check in checks if not check.present]
    return {
        "passed": passed,
        "total": len(checks),
        "complete": not missing,
        "missing": len(missing),
        "checks": [asdict(check) for check in checks],
        "findings": missing,
    }
