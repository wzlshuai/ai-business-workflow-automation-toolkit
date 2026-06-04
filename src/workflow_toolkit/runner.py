from __future__ import annotations

from .csv_cleaner import CsvCleaner
from .document_processor import DocumentProcessor
from .models import WorkflowResult
from .report_writer import write_issue_csv, write_markdown_report


class WorkflowRunner:
    def __init__(self) -> None:
        self.document_processor = DocumentProcessor()
        self.csv_cleaner = CsvCleaner()

    def run(
        self,
        documents_dir: str,
        csv_input: str,
        cleaned_csv: str,
        issues_csv: str,
        report_path: str,
    ) -> WorkflowResult:
        summaries = self.document_processor.process_directory(documents_dir)
        csv_result = self.csv_cleaner.clean(csv_input, cleaned_csv)
        result = WorkflowResult(document_summaries=summaries, csv_result=csv_result)
        write_issue_csv(csv_result.issues, issues_csv)
        write_markdown_report(result, report_path)
        return result

