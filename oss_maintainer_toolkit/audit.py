"""Presence-only checks for common open-source repository essentials."""

from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    """The result of checking for one repository file."""

    path: str
    present: bool


REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/tests.yml",
)


def audit_repository(root: Path) -> list[Check]:
    """Check for baseline documentation and workflows under ``root``.

    This reports file presence only; it does not assess policy quality or project
    eligibility. The root must already be an existing directory.
    """
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    return [Check(path=relative, present=(root / relative).is_file()) for relative in REQUIRED_FILES]


def results_as_dict(checks: list[Check]) -> dict[str, object]:
    """Convert audit results to a stable, JSON-serializable shape."""
    passed = sum(check.present for check in checks)
    return {
        "passed": passed,
        "total": len(checks),
        "complete": passed == len(checks),
        "checks": [asdict(check) for check in checks],
    }
