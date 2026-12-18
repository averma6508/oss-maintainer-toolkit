import tempfile
import unittest
from pathlib import Path

from oss_maintainer_toolkit.audit import REQUIRED_FILES, audit_repository, results_as_dict
from oss_maintainer_toolkit.html_report import build_html_report


class AuditRepositoryTests(unittest.TestCase):
    def test_complete_repository_passes(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            for relative_path in REQUIRED_FILES:
                file_path = root / relative_path
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_text("example", encoding="utf-8")

            result = results_as_dict(audit_repository(root))

        self.assertTrue(result["complete"])
        self.assertEqual(result["passed"], len(REQUIRED_FILES))

    def test_missing_files_are_reported_without_hiding_present_files(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "README.md").write_text("hello", encoding="utf-8")

            checks = audit_repository(root)

        by_path = {check.path: check.present for check in checks}
        self.assertTrue(by_path["README.md"])
        self.assertFalse(by_path["LICENSE"])
        result = results_as_dict(checks)
        self.assertFalse(result["complete"])
        self.assertEqual(result["missing"], len(REQUIRED_FILES) - 1)
        self.assertEqual(result["findings"][0]["priority"], "P1")
        self.assertTrue(result["findings"][0]["recommendation"])

    def test_non_directory_root_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            file_path = Path(temporary_directory) / "file"
            file_path.write_text("not a directory", encoding="utf-8")

            with self.assertRaises(NotADirectoryError):
                audit_repository(file_path)

    def test_html_report_is_offline_filterable_and_escapes_project_name(self):
        with tempfile.TemporaryDirectory(prefix="<img src=x onerror=alert(1)>") as temporary_directory:
            root = Path(temporary_directory)
            result = results_as_dict(audit_repository(root))

            report = build_html_report(root.name, result)

        self.assertIn("&lt;img", report)
        self.assertNotIn("<img src=x", report)
        self.assertIn('id="category"', report)
        self.assertIn("addEventListener", report)
        self.assertIn("eligibility decision", report)
        self.assertNotIn("https://", report)


if __name__ == "__main__":
    unittest.main()
