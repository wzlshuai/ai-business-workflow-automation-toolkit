from __future__ import annotations

import csv
from pathlib import Path

from .models import CsvCleanResult, CsvIssue


REQUIRED_FIELDS = ["request_id", "owner", "department", "priority", "status"]
VALID_PRIORITIES = {"low", "medium", "high"}
VALID_STATUSES = {"new", "in_progress", "done", "blocked"}


class CsvCleaner:
    def clean(self, source_path: str | Path, output_path: str | Path) -> CsvCleanResult:
        source = Path(source_path)
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        with source.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            fieldnames = reader.fieldnames or REQUIRED_FIELDS

        seen_ids: set[str] = set()
        cleaned_rows = []
        issues: list[CsvIssue] = []

        for index, row in enumerate(rows, start=2):
            cleaned = {field: (row.get(field, "") or "").strip() for field in fieldnames}
            request_id = cleaned.get("request_id", "")

            for field in REQUIRED_FIELDS:
                if not cleaned.get(field):
                    issues.append(
                        CsvIssue(
                            row_number=index,
                            field=field,
                            issue_type="missing_value",
                            value="",
                            suggestion=f"Fill the required field: {field}.",
                        )
                    )

            if request_id:
                if request_id in seen_ids:
                    issues.append(
                        CsvIssue(
                            row_number=index,
                            field="request_id",
                            issue_type="duplicate_id",
                            value=request_id,
                            suggestion="Merge duplicate requests or assign a unique request_id.",
                        )
                    )
                seen_ids.add(request_id)

            priority = cleaned.get("priority", "").lower()
            if priority and priority not in VALID_PRIORITIES:
                issues.append(
                    CsvIssue(
                        row_number=index,
                        field="priority",
                        issue_type="invalid_priority",
                        value=cleaned.get("priority", ""),
                        suggestion="Use one of: low, medium, high.",
                    )
                )
                cleaned["priority"] = "medium"

            status = cleaned.get("status", "").lower()
            if status and status not in VALID_STATUSES:
                issues.append(
                    CsvIssue(
                        row_number=index,
                        field="status",
                        issue_type="invalid_status",
                        value=cleaned.get("status", ""),
                        suggestion="Use one of: new, in_progress, done, blocked.",
                    )
                )
                cleaned["status"] = "new"

            cleaned_rows.append(cleaned)

        with output.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(cleaned_rows)

        return CsvCleanResult(
            source=str(source),
            total_rows=len(rows),
            cleaned_rows=len(cleaned_rows),
            issue_count=len(issues),
            issues=issues,
        )

