from pathlib import Path

from workflow_toolkit.csv_cleaner import CsvCleaner


def test_csv_cleaner_detects_duplicate_and_invalid_values(tmp_path: Path) -> None:
    source = tmp_path / "requests.csv"
    output = tmp_path / "cleaned.csv"
    source.write_text(
        "request_id,owner,department,priority,status\n"
        "REQ-001,Alice,Ops,urgent,open\n"
        "REQ-001,Bob,Data,high,done\n",
        encoding="utf-8",
    )

    result = CsvCleaner().clean(source, output)

    assert result.issue_count == 3
    assert output.exists()
    assert any(issue.issue_type == "duplicate_id" for issue in result.issues)

