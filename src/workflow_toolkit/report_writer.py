from __future__ import annotations

import csv
from pathlib import Path

from .models import CsvIssue, WorkflowResult


def write_issue_csv(issues: list[CsvIssue], output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["row_number", "field", "issue_type", "value", "suggestion"],
        )
        writer.writeheader()
        for issue in issues:
            writer.writerow(
                {
                    "row_number": issue.row_number,
                    "field": issue.field,
                    "issue_type": issue.issue_type,
                    "value": issue.value,
                    "suggestion": issue.suggestion,
                }
            )


def write_markdown_report(result: WorkflowResult, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# AI Business Workflow Automation Report",
        "",
        "## Document Processing",
        "",
        f"- Processed documents: {len(result.document_summaries)}",
        "",
    ]

    for index, summary in enumerate(result.document_summaries, start=1):
        lines.extend(
            [
                f"### Document {index}: {summary.source}",
                "",
                f"- Summary: {summary.summary}",
                f"- Risk flags: {', '.join(summary.risk_flags) if summary.risk_flags else 'None'}",
                "",
                "Action items:",
                "",
            ]
        )
        lines.extend(f"- {item}" for item in summary.action_items)
        lines.append("")

    csv_result = result.csv_result
    lines.extend(
        [
            "## CSV Data Quality",
            "",
            f"- Source: {csv_result.source}",
            f"- Total rows: {csv_result.total_rows}",
            f"- Cleaned rows: {csv_result.cleaned_rows}",
            f"- Issue count: {csv_result.issue_count}",
            "",
        ]
    )

    if csv_result.issues:
        lines.append("### Issues")
        lines.append("")
        for issue in csv_result.issues:
            lines.append(
                f"- Row {issue.row_number}, `{issue.field}`: {issue.issue_type} "
                f"({issue.value or 'empty'}) -> {issue.suggestion}"
            )
    else:
        lines.append("No CSV quality issue was detected.")

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "All sample data is simulated and sanitized. This project demonstrates business workflow automation without using private or clinical data.",
        ]
    )

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

