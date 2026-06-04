from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentSummary:
    source: str
    summary: str
    action_items: list[str]
    risk_flags: list[str]


@dataclass(frozen=True)
class CsvIssue:
    row_number: int
    field: str
    issue_type: str
    value: str
    suggestion: str


@dataclass(frozen=True)
class CsvCleanResult:
    source: str
    total_rows: int
    cleaned_rows: int
    issue_count: int
    issues: list[CsvIssue]


@dataclass(frozen=True)
class WorkflowResult:
    document_summaries: list[DocumentSummary]
    csv_result: CsvCleanResult

