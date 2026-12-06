
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.dataset_inspector.report import (
    Report,
    TextReport,
    JSONReport,
)


class TestReports(unittest.TestCase):

    def setUp(self):
        self.summary = {
            "total_images": 3,
            "images_by_extension": {
                ".jpg": 2,
                ".png": 1,
            },
            "total_size_bytes": 100,
        }

        self.validation = {
            "empty_directories": [],
            "unsupported_files": [],
            "empty_images": [],
        }

    def test_report_is_abstract(self):
        with self.assertRaises(TypeError):
            Report(self.summary, self.validation)

    def test_text_report_generates_content(self):
        report = TextReport(self.summary, self.validation)
        content = report.generate()

        self.assertIn("DATASET INSPECTOR REPORT", content)
        self.assertIn("Total images: 3", content)

    def test_json_report_generates_valid_json(self):
        report = JSONReport(self.summary, self.validation)
        content = report.generate()

        data = json.loads(content)

        self.assertEqual(data["summary"]["total_images"], 3)

    def test_text_report_saves_file(self):
        with TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "reports" / "report.txt"

            report = TextReport(self.summary, self.validation)
            result = report.save(output)

            self.assertTrue(result.exists())
            self.assertIn("DATASET INSPECTOR REPORT", result.read_text(encoding="utf-8"))

    def test_json_report_saves_file(self):
        with TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "reports" / "report.json"

            report = JSONReport(self.summary, self.validation)
            result = report.save(output)

            data = json.loads(result.read_text(encoding="utf-8"))

            self.assertEqual(data["summary"]["total_images"], 3)


if __name__ == "__main__":
    unittest.main()
