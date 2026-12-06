
import argparse
import sys
from pathlib import Path

from src.dataset_inspector.dataset import Dataset
from src.dataset_inspector.analyzer import DatasetAnalyzer
from src.dataset_inspector.validators import DatasetValidator
from src.dataset_inspector.report import TextReport, JSONReport


def create_parser():
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Analyze and validate image datasets."
    )

    parser.add_argument(
        "dataset_path",
        help="Path to the dataset directory."
    )

    parser.add_argument(
        "--format",
        choices=["txt", "json"],
        default="txt",
        help="Report format. Default: txt."
    )

    parser.add_argument(
        "--output",
        help="Custom path for the generated report."
    )

    return parser


def main(argv=None):
    """Run the Dataset Inspector application."""
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        dataset = Dataset(args.dataset_path)

        analyzer = DatasetAnalyzer(dataset)
        validator = DatasetValidator(analyzer)

        summary = analyzer.generate_summary()
        validation = validator.generate_validation_report()

        report_classes = {
            "txt": TextReport,
            "json": JSONReport,
        }

        report_class = report_classes[args.format]
        report = report_class(summary, validation)

        if args.output:
            output_path = Path(args.output)
        else:
            output_path = Path("reports") / f"dataset_report.{args.format}"

        report.save(output_path)

        print("\nDATASET ANALYSIS COMPLETED")
        print(f"Images found: {summary['total_images']}")
        print(f"Total size: {summary['total_size_bytes']} bytes")
        print(f"Report saved to: {output_path}")

        print("\nVALIDATION RESULTS")
        print(
            f"Empty directories: "
            f"{len(validation['empty_directories'])}"
        )
        print(
            f"Unsupported files: "
            f"{len(validation['unsupported_files'])}"
        )
        print(
            f"Empty images: "
            f"{len(validation['empty_images'])}"
        )

        return 0

    except (OSError, ValueError, TypeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
