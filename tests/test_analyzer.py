
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.dataset_inspector.dataset import Dataset
from src.dataset_inspector.analyzer import DatasetAnalyzer


class TestDatasetAnalyzer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

        (self.root / "image1.jpg").write_bytes(b"12345")
        (self.root / "image2.png").write_bytes(b"12345678")
        (self.root / "document.txt").write_text("Example document")

        subfolder = self.root / "subfolder"
        subfolder.mkdir()

        (subfolder / "image3.JPG").write_bytes(b"123")

        self.dataset = Dataset(self.root)
        self.analyzer = DatasetAnalyzer(self.dataset)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_iter_files_finds_all_files(self):
        files = list(self.analyzer.iter_files())

        self.assertEqual(len(files), 4)

    def test_iter_images_ignores_unsupported_files(self):
        images = list(self.analyzer.iter_images())

        self.assertEqual(len(images), 3)

    def test_count_by_extension(self):
        result = self.analyzer.count_by_extension()

        self.assertEqual(
            result,
            {
                ".jpg": 2,
                ".png": 1,
            }
        )

    def test_calculate_total_size(self):
        result = self.analyzer.calculate_total_size()

        self.assertEqual(result, 16)

    def test_generate_summary(self):
        result = self.analyzer.generate_summary()

        self.assertEqual(result["total_images"], 3)
        self.assertEqual(result["total_size_bytes"], 16)

    def test_analyzer_rejects_invalid_object(self):
        with self.assertRaises(TypeError):
            DatasetAnalyzer("invalid dataset")


if __name__ == "__main__":
    unittest.main()
