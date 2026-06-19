from datetime import date
from pathlib import Path

from workflow_toolkit.requirement_manager import RequirementManager


def test_requirement_manager_generates_import_and_report(tmp_path: Path) -> None:
    source = tmp_path / "requirements.csv"
    export = tmp_path / "import.csv"
    issues = tmp_path / "issues.csv"
    report = tmp_path / "report.md"
    source.write_text(
        "requirement_id,title,description,owner,priority,status,acceptance_criteria,due_date,source,analysis_status\n"
        "REQ-001,Valid requirement,A sufficiently detailed requirement description,Alice,high,approved,"
        "The output contains the expected record,2026-07-20,meeting,analyzed\n"
        "REQ-002,Needs clarification,short,,urgent,open,,2026-06-01,email,pending\n",
        encoding="utf-8",
    )

    result = RequirementManager().process(
        source,
        export,
        issues,
        report,
        today=date(2026, 6, 19),
    )

    assert result.total_requirements == 2
    assert result.ready_for_import == 1
    assert result.needs_analysis == 1
    assert result.overdue == 1
    assert export.exists()
    assert issues.exists()
    assert "Requirements Needing Attention" in report.read_text(encoding="utf-8")


def test_requirement_manager_detects_duplicate_ids(tmp_path: Path) -> None:
    source = tmp_path / "requirements.csv"
    header = (
        "requirement_id,title,description,owner,priority,status,"
        "acceptance_criteria,due_date,source,analysis_status\n"
    )
    row = (
        "REQ-001,Title,A sufficiently detailed requirement description,Alice,"
        "medium,approved,A measurable acceptance result,2026-07-20,meeting,analyzed\n"
    )
    source.write_text(header + row + row, encoding="utf-8")

    result = RequirementManager().process(
        source,
        tmp_path / "import.csv",
        tmp_path / "issues.csv",
        tmp_path / "report.md",
        today=date(2026, 6, 19),
    )

    assert any(issue.issue_type == "duplicate_requirement_id" for issue in result.issues)
