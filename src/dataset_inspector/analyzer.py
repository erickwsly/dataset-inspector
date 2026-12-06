
from collections import Counter

from src.dataset_inspector.dataset import Dataset


class DatasetAnalyzer:
    """Analyze files and images inside a dataset."""

    IMAGE_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".gif",
        ".tiff",
        ".tif",
        ".webp",
    }

    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("Expected a Dataset object.")

        self.dataset = dataset

    def iter_files(self):
        """Generate all files inside the dataset recursively."""
        for path in self.dataset.root_path.rglob("*"):
            if path.is_file():
                yield path

    def iter_images(self):
        """Generate only supported image files."""
        for path in self.iter_files():
            if path.suffix.lower() in self.IMAGE_EXTENSIONS:
                yield path

    def count_by_extension(self):
        """Count image files grouped by extension."""
        extensions = Counter(
            path.suffix.lower()
            for path in self.iter_images()
        )

        return dict(sorted(extensions.items()))

    def calculate_total_size(self):
        """Calculate the total size of image files in bytes."""
        return sum(
            path.stat().st_size
            for path in self.iter_images()
        )

    def generate_summary(self):
        """Generate a summary of the dataset."""
        extension_counts = self.count_by_extension()

        return {
            "total_images": sum(extension_counts.values()),
            "images_by_extension": extension_counts,
            "total_size_bytes": self.calculate_total_size(),
        }
