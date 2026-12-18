"""Command-line interface for the maintainer toolkit."""

import argparse
import json
from pathlib import Path

from .audit import audit_repository, results_as_dict


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a repository for common open-source project essentials."
    )
    parser.add_argument("root", type=Path, help="repository directory to audit")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args(argv)

    try:
        checks = audit_repository(args.root)
    except NotADirectoryError as error:
        parser.error(str(error))

    result = results_as_dict(checks)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for check in checks:
            status = "PASS" if check.present else "MISSING"
            print(f"[{status}] {check.path}")
        print(f"\n{result['passed']}/{result['total']} checks passed")

    return 0 if result["complete"] else 1
