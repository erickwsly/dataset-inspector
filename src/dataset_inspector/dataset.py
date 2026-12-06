
from pathlib import Path


class Dataset:
    """Represent a local image dataset."""

    def __init__(self, root_path):
        self._root_path = Path(root_path)

        if not self._root_path.exists():
            raise FileNotFoundError(
                f"Dataset directory not found: {self._root_path}"
            )

        if not self._root_path.is_dir():
            raise NotADirectoryError(
                f"The provided path is not a directory: {self._root_path}"
            )

    @property
    def root_path(self):
        """Return the dataset root directory."""
        return self._root_path
