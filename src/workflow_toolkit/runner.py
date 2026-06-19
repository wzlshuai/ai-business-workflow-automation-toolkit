from __future__ import annotations

from .csv_cleaner import CsvCleaner
from .document_processor import DocumentProcessor
from .models import WorkflowResult
from .requirement_manager import RequirementManager
from .report_writer import write_issue_csv, write_markdown_report


class WorkflowRunner:
    def __init__(self) -> None:
        self.document_processor = DocumentProcessor()
        self.csv_cleaner = CsvCleaner()
        self.requirement_manager = RequirementManager()

    def run(
        self,
        documents_dir: str,
        csv_input: str,
        cleaned_csv: str,
        issues_csv: str,
        report_path: str,
        requirements_input: str | None = None,
        requirements_export: str = "outputs/requirements_import_ready.csv",
        requirements_issues: str = "outputs/requirements_issues.csv",
        requirements_report: str = "outputs/requirements_report.md",
    ) -> WorkflowResult:
        summaries = self.document_processor.process_directory(documents_dir)
        csv_result = self.csv_cleaner.clean(csv_input, cleaned_csv)
        requirement_result = None
        if requirements_input:
            requirement_result = self.requirement_manager.process(
                source_path=requirements_input,
                export_path=requirements_export,
                issues_path=requirements_issues,
                report_path=requirements_report,
            )
        result = WorkflowResult(
            document_summaries=summaries,
            csv_result=csv_result,
            requirement_result=requirement_result,
        )
        write_issue_csv(csv_result.issues, issues_csv)
        write_markdown_report(result, report_path)
        return result
