from __future__ import annotations

import csv
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from .models import RequirementIssue, RequirementProcessResult


REQUIRED_FIELDS = [
    "requirement_id",
    "title",
    "description",
    "owner",
    "priority",
    "status",
    "acceptance_criteria",
]
EXPORT_FIELDS = [
    "requirement_id",
    "title",
    "description",
    "owner",
    "priority",
    "status",
    "acceptance_criteria",
    "due_date",
    "source",
    "analysis_status",
    "import_readiness",
]
VALID_PRIORITIES = {"low", "medium", "high", "critical"}
VALID_STATUSES = {"new", "in_analysis", "approved", "in_progress", "blocked", "done"}
VALID_ANALYSIS_STATUSES = {"pending", "analyzed", "clarification_needed"}


class RequirementManager:
    """Validate and standardize a requirement backlog for tool import and reporting."""

    def process(
        self,
        source_path: str | Path,
        export_path: str | Path,
        issues_path: str | Path,
        report_path: str | Path,
        today: date | None = None,
    ) -> RequirementProcessResult:
        source = Path(source_path)
        export = Path(export_path)
        issues_output = Path(issues_path)
        report = Path(report_path)
        current_date = today or date.today()

        with source.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        normalized_rows: list[dict[str, str]] = []
        issues: list[RequirementIssue] = []
        seen_ids: set[str] = set()
        status_counts: Counter[str] = Counter()
        priority_counts: Counter[str] = Counter()
        ready_for_import = 0
        needs_analysis = 0
        blocked = 0
        overdue = 0

        for row_number, raw_row in enumerate(rows, start=2):
            row = {field: (raw_row.get(field, "") or "").strip() for field in EXPORT_FIELDS}
            requirement_id = row["requirement_id"]
            row["priority"] = row["priority"].lower()
            row["status"] = row["status"].lower()
            row["analysis_status"] = row["analysis_status"].lower() or "pending"
            row["source"] = row["source"] or "business_request"

            for field in REQUIRED_FIELDS:
                if not row[field]:
                    issues.append(
                        RequirementIssue(
                            row_number=row_number,
                            requirement_id=requirement_id or "(missing)",
                            issue_type="missing_required_field",
                            detail=f"Required field '{field}' is empty.",
                            recommended_action=f"Clarify and complete {field} before import.",
                        )
                    )

            if requirement_id:
                if requirement_id in seen_ids:
                    issues.append(
                        RequirementIssue(
                            row_number=row_number,
                            requirement_id=requirement_id,
                            issue_type="duplicate_requirement_id",
                            detail="The requirement ID already exists in the backlog.",
                            recommended_action="Merge duplicates or assign a unique requirement ID.",
                        )
                    )
                seen_ids.add(requirement_id)

            if row["priority"] not in VALID_PRIORITIES:
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="invalid_priority",
                        detail=f"Unsupported priority: {row['priority'] or '(empty)'}.",
                        recommended_action="Use low, medium, high, or critical.",
                    )
                )
                row["priority"] = "medium"

            if row["status"] not in VALID_STATUSES:
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="invalid_status",
                        detail=f"Unsupported status: {row['status'] or '(empty)'}.",
                        recommended_action="Use new, in_analysis, approved, in_progress, blocked, or done.",
                    )
                )
                row["status"] = "new"

            if row["analysis_status"] not in VALID_ANALYSIS_STATUSES:
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="invalid_analysis_status",
                        detail=f"Unsupported analysis status: {row['analysis_status']}.",
                        recommended_action="Use pending, analyzed, or clarification_needed.",
                    )
                )
                row["analysis_status"] = "pending"

            if row["analysis_status"] != "analyzed":
                needs_analysis += 1
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="analysis_incomplete",
                        detail=f"Analysis status is '{row['analysis_status']}'.",
                        recommended_action="Complete requirement analysis or request clarification.",
                    )
                )

            if len(row["description"]) < 20:
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="description_too_short",
                        detail="Description has fewer than 20 characters.",
                        recommended_action="Add business context, expected behavior, and constraints.",
                    )
                )

            if row["acceptance_criteria"] and len(row["acceptance_criteria"]) < 15:
                issues.append(
                    RequirementIssue(
                        row_number=row_number,
                        requirement_id=requirement_id or "(missing)",
                        issue_type="weak_acceptance_criteria",
                        detail="Acceptance criteria may not be testable or specific enough.",
                        recommended_action="Rewrite as a measurable, verifiable outcome.",
                    )
                )

            if row["status"] == "blocked":
                blocked += 1

            if row["due_date"]:
                try:
                    due_date = datetime.strptime(row["due_date"], "%Y-%m-%d").date()
                    if due_date < current_date and row["status"] != "done":
                        overdue += 1
                        issues.append(
                            RequirementIssue(
                                row_number=row_number,
                                requirement_id=requirement_id or "(missing)",
                                issue_type="overdue_requirement",
                                detail=f"Due date {row['due_date']} has passed.",
                                recommended_action="Confirm a new due date or escalate the delivery risk.",
                            )
                        )
                except ValueError:
                    issues.append(
                        RequirementIssue(
                            row_number=row_number,
                            requirement_id=requirement_id or "(missing)",
                            issue_type="invalid_due_date",
                            detail=f"Invalid due date: {row['due_date']}.",
                            recommended_action="Use YYYY-MM-DD format.",
                        )
                    )

            blocking_issue_types = {
                issue.issue_type
                for issue in issues
                if issue.row_number == row_number
                and issue.issue_type
                in {
                    "missing_required_field",
                    "duplicate_requirement_id",
                    "invalid_due_date",
                    "analysis_incomplete",
                    "description_too_short",
                    "weak_acceptance_criteria",
                }
            }
            row["import_readiness"] = "ready" if not blocking_issue_types else "needs_review"
            if row["import_readiness"] == "ready":
                ready_for_import += 1

            status_counts[row["status"]] += 1
            priority_counts[row["priority"]] += 1
            normalized_rows.append(row)

        result = RequirementProcessResult(
            source=str(source),
            total_requirements=len(rows),
            ready_for_import=ready_for_import,
            needs_analysis=needs_analysis,
            blocked=blocked,
            overdue=overdue,
            issues=issues,
            status_counts=dict(sorted(status_counts.items())),
            priority_counts=dict(sorted(priority_counts.items())),
        )

        self._write_export(normalized_rows, export)
        self._write_issues(issues, issues_output)
        self._write_report(result, normalized_rows, report, current_date)
        return result

    @staticmethod
    def _write_export(rows: list[dict[str, str]], output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=EXPORT_FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def _write_issues(issues: list[RequirementIssue], output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "row_number",
                    "requirement_id",
                    "issue_type",
                    "detail",
                    "recommended_action",
                ],
            )
            writer.writeheader()
            for issue in issues:
                writer.writerow(issue.__dict__)

    @staticmethod
    def _write_report(
        result: RequirementProcessResult,
        rows: list[dict[str, str]],
        output_path: Path,
        current_date: date,
    ) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# Requirement Analysis and Import Readiness Report",
            "",
            f"Generated on: {current_date.isoformat()}",
            "",
            "## Executive Summary",
            "",
            f"- Total requirements: {result.total_requirements}",
            f"- Ready for import: {result.ready_for_import}",
            f"- Need review: {result.total_requirements - result.ready_for_import}",
            f"- Analysis incomplete: {result.needs_analysis}",
            f"- Blocked: {result.blocked}",
            f"- Overdue: {result.overdue}",
            "",
            "## Status Distribution",
            "",
        ]
        lines.extend(f"- {key}: {value}" for key, value in result.status_counts.items())
        lines.extend(["", "## Priority Distribution", ""])
        lines.extend(f"- {key}: {value}" for key, value in result.priority_counts.items())
        lines.extend(["", "## Requirements Needing Attention", ""])

        needs_attention = [row for row in rows if row["import_readiness"] != "ready"]
        if needs_attention:
            for row in needs_attention:
                lines.append(
                    f"- **{row['requirement_id'] or '(missing ID)'} - {row['title'] or '(untitled)'}**: "
                    f"status={row['status']}, analysis={row['analysis_status']}, "
                    f"owner={row['owner'] or '(unassigned)'}"
                )
        else:
            lines.append("- No requirement needs review.")

        lines.extend(["", "## Detailed Issues", ""])
        if result.issues:
            for issue in result.issues:
                lines.append(
                    f"- Row {issue.row_number} / {issue.requirement_id}: "
                    f"{issue.issue_type} - {issue.detail} "
                    f"Action: {issue.recommended_action}"
                )
        else:
            lines.append("- No issue detected.")

        lines.extend(
            [
                "",
                "## Suggested Project Workflow",
                "",
                "1. Collect requirements from project stakeholders.",
                "2. Run validation and standardization.",
                "3. Clarify incomplete or ambiguous requirements.",
                "4. Review the import-ready CSV.",
                "5. Upload approved requirements to DOORS, Codebeamer, or a similar tool.",
                "6. Track status changes and regenerate the report.",
                "",
                "All data in this demonstration is simulated and sanitized.",
            ]
        )
        output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
