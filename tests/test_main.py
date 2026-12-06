
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.dataset_inspector.main import main


class TestMain(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

        (self.root / "image1.jpg").write_bytes(b"image data")
        (self.root / "image2.png").write_bytes(b"another image")
        (self.root / "document.txt").write_text("Example document")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_main_generates_text_report(self):
        output = self.root / "result.txt"

        result = main([
            str(self.root),
            "--format",
            "txt",
            "--output",
            str(output),
        ])

        self.assertEqual(result, 0)
        self.assertTrue(output.exists())
        self.assertIn(
            "DATASET INSPECTOR REPORT",
            output.read_text(encoding="utf-8")
        )

    def test_main_generates_json_report(self):
        output = self.root / "result.json"

        result = main([
            str(self.root),
            "--format",
            "json",
            "--output",
            str(output),
        ])

        self.assertEqual(result, 0)
        self.assertTrue(output.exists())

        data = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(data["summary"]["total_images"], 2)

    def test_main_handles_invalid_dataset(self):
        invalid_path = self.root / "missing"

        result = main([str(invalid_path)])

        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()
