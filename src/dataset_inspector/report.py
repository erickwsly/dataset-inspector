
import json
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path


class Report(ABC):
    """Base class for dataset reports."""

    def __init__(self, summary, validation):
        self.summary = summary
        self.validation = validation

    @abstractmethod
    def generate(self):
        """Generate the report content."""
        pass

    def save(self, output_path):
        """Save the generated report to a file."""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        output_path.write_text(
            self.generate(),
            encoding="utf-8"
        )

        return output_path


class TextReport(Report):
    """Generate reports in plain text format."""

    def generate(self):
        lines = [
            "DATASET INSPECTOR REPORT",
            "=" * 40,
            f"Generated at: {datetime.now().isoformat(timespec='seconds')}",
            "",
            "DATASET SUMMARY",
            "-" * 40,
            f"Total images: {self.summary['total_images']}",
            f"Total size: {self.summary['total_size_bytes']} bytes",
            "",
            "Images by extension:",
        ]

        for extension, count in self.summary["images_by_extension"].items():
            lines.append(f"  {extension}: {count}")

        lines.extend([
            "",
            "VALIDATION RESULTS",
            "-" * 40,
            f"Empty directories: {len(self.validation['empty_directories'])}",
            f"Unsupported files: {len(self.validation['unsupported_files'])}",
            f"Empty images: {len(self.validation['empty_images'])}",
        ])

        return "\n".join(lines)


class JSONReport(Report):
    """Generate reports in JSON format."""

    def generate(self):
        data = {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "summary": self.summary,
            "validation": {
                "empty_directories": [
                    str(path)
                    for path in self.validation["empty_directories"]
                ],
                "unsupported_files": [
                    str(path)
                    for path in self.validation["unsupported_files"]
                ],
                "empty_images": [
                    str(path)
                    for path in self.validation["empty_images"]
                ],
            },
        }

        return json.dumps(data, indent=4, ensure_ascii=False)
