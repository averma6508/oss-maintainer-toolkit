"""Command-line interface for the maintainer toolkit."""

import argparse
import json
from pathlib import Path

from .audit import audit_repository, results_as_dict
from .html_report import build_html_report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Create a private, local action plan for open-source project essentials."
    )
    parser.add_argument("root", type=Path, help="repository directory to audit")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="print machine-readable JSON")
    output.add_argument("--html", type=Path, metavar="FILE", help="write a filterable HTML report")
    args = parser.parse_args(argv)

    try:
        checks = audit_repository(args.root)
    except NotADirectoryError as error:
        parser.error(str(error))

    result = results_as_dict(checks)
    if args.json:
        print(json.dumps(result, indent=2))
    elif args.html:
        try:
            args.html.write_text(
                build_html_report(args.root.name, result),
                encoding="utf-8",
            )
        except OSError as error:
            parser.error(f"Cannot write report: {error}")
        print(f"Report written to {args.html}")
        print(f"{result['missing']} recommended action(s); no score or eligibility judgment.")
    else:
        for check in checks:
            status = "READY" if check.present else f"{check.priority} ACTION"
            print(f"[{status}] {check.path}")
            if not check.present:
                print(f"        {check.recommendation}")
        print(f"\n{result['passed']}/{result['total']} essentials present")

    return 0 if result["complete"] else 1
