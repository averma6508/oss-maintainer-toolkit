import tempfile
import unittest
from pathlib import Path

from oss_maintainer_toolkit.audit import REQUIRED_FILES, audit_repository, results_as_dict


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
        self.assertFalse(results_as_dict(checks)["complete"])

    def test_non_directory_root_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            file_path = Path(temporary_directory) / "file"
            file_path.write_text("not a directory", encoding="utf-8")

            with self.assertRaises(NotADirectoryError):
                audit_repository(file_path)


if __name__ == "__main__":
    unittest.main()
