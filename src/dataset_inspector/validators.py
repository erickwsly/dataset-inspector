
from src.dataset_inspector.analyzer import DatasetAnalyzer


class DatasetValidator:
    """Validate the structure and files of a dataset."""

    def __init__(self, analyzer):
        if not isinstance(analyzer, DatasetAnalyzer):
            raise TypeError("Expected a DatasetAnalyzer object.")

        self.analyzer = analyzer

    def find_empty_directories(self):
        """Find directories without files or subdirectories."""
        empty_directories = []

        for path in self.analyzer.dataset.root_path.rglob("*"):
            if path.is_dir() and not any(path.iterdir()):
                empty_directories.append(path)

        return empty_directories

    def find_unsupported_files(self):
        """Find files that are not supported image formats."""
        unsupported_files = []

        for path in self.analyzer.iter_files():
            if path.suffix.lower() not in self.analyzer.IMAGE_EXTENSIONS:
                unsupported_files.append(path)

        return unsupported_files

    def find_empty_images(self):
        """Find supported image files with zero bytes."""
        empty_images = []

        for path in self.analyzer.iter_images():
            if path.stat().st_size == 0:
                empty_images.append(path)

        return empty_images

    def generate_validation_report(self):
        """Generate a complete validation report."""
        return {
            "empty_directories": self.find_empty_directories(),
            "unsupported_files": self.find_unsupported_files(),
            "empty_images": self.find_empty_images(),
        }
