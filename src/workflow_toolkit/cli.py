from __future__ import annotations

import argparse

from .runner import WorkflowRunner


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run AI-assisted business workflow automation demo.")
    parser.add_argument("--documents", default="data/sample_documents", help="Directory containing simulated business documents.")
    parser.add_argument("--csv-input", default="data/sample_requests.csv", help="Input business request CSV.")
    parser.add_argument("--cleaned-csv", default="outputs/cleaned_requests.csv", help="Cleaned CSV output path.")
    parser.add_argument("--issues-csv", default="outputs/data_quality_issues.csv", help="CSV issue output path.")
    parser.add_argument("--report", default="outputs/report.md", help="Markdown report output path.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = WorkflowRunner().run(
        documents_dir=args.documents,
        csv_input=args.csv_input,
        cleaned_csv=args.cleaned_csv,
        issues_csv=args.issues_csv,
        report_path=args.report,
    )
    print(f"Processed documents: {len(result.document_summaries)}")
    print(f"CSV issues: {result.csv_result.issue_count}")
    print(f"Report: {args.report}")


if __name__ == "__main__":
    main()

