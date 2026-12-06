
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.dataset_inspector.dataset import Dataset


class TestDataset(unittest.TestCase):

    def test_dataset_accepts_existing_directory(self):
        with TemporaryDirectory() as temp_dir:
            dataset = Dataset(temp_dir)

            self.assertEqual(
                dataset.root_path,
                Path(temp_dir)
            )

    def test_dataset_rejects_nonexistent_directory(self):
        with TemporaryDirectory() as temp_dir:
            invalid_path = Path(temp_dir) / "missing"

            with self.assertRaises(FileNotFoundError):
                Dataset(invalid_path)

    def test_dataset_rejects_file_instead_of_directory(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "example.txt"
            file_path.touch()

            with self.assertRaises(NotADirectoryError):
                Dataset(file_path)


if __name__ == "__main__":
    unittest.main()
