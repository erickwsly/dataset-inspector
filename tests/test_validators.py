
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.dataset_inspector.dataset import Dataset
from src.dataset_inspector.analyzer import DatasetAnalyzer
from src.dataset_inspector.validators import DatasetValidator


class TestDatasetValidator(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

        (self.root / "valid.jpg").write_bytes(b"image data")
        (self.root / "empty.png").write_bytes(b"")
        (self.root / "document.txt").write_text("Example")

        empty_folder = self.root / "empty_folder"
        empty_folder.mkdir()

        self.dataset = Dataset(self.root)
        self.analyzer = DatasetAnalyzer(self.dataset)
        self.validator = DatasetValidator(self.analyzer)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_find_empty_directories(self):
        result = self.validator.find_empty_directories()

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "empty_folder")

    def test_find_unsupported_files(self):
        result = self.validator.find_unsupported_files()

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "document.txt")

    def test_find_empty_images(self):
        result = self.validator.find_empty_images()

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "empty.png")

    def test_generate_validation_report(self):
        result = self.validator.generate_validation_report()

        self.assertEqual(len(result["empty_directories"]), 1)
        self.assertEqual(len(result["unsupported_files"]), 1)
        self.assertEqual(len(result["empty_images"]), 1)

    def test_validator_rejects_invalid_object(self):
        with self.assertRaises(TypeError):
            DatasetValidator("invalid analyzer")


if __name__ == "__main__":
    unittest.main()
