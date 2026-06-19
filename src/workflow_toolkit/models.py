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
    requirement_result: "RequirementProcessResult | None" = None


@dataclass(frozen=True)
class RequirementIssue:
    row_number: int
    requirement_id: str
    issue_type: str
    detail: str
    recommended_action: str


@dataclass(frozen=True)
class RequirementProcessResult:
    source: str
    total_requirements: int
    ready_for_import: int
    needs_analysis: int
    blocked: int
    overdue: int
    issues: list[RequirementIssue]
    status_counts: dict[str, int]
    priority_counts: dict[str, int]
