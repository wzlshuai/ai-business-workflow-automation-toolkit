# Requirements & Business Workflow Automation Toolkit

A lightweight Python toolkit for requirement backlog validation, import preparation, project reporting, document summarization, and CSV data-quality checks.

The project simulates a project requirement support workflow: collect requirements, identify incomplete analysis, standardize fields, generate an import-ready CSV for tools such as DOORS or Codebeamer, and produce a review report for the project team.

## Features

- Validate requirement IDs, titles, owners, descriptions, priorities, statuses, acceptance criteria, and due dates.
- Detect duplicate IDs, incomplete analysis, weak acceptance criteria, overdue items, blocked items, and invalid values.
- Generate:
  - a standardized requirement CSV for import review
  - a structured issue list with recommended actions
  - a Markdown requirement analysis and status report
- Process simulated business documents.
- Generate document summaries, action items, and risk flags with an offline mock AI helper.
- Clean business request CSV data.
- Detect common data quality issues:
  - missing required fields
  - duplicate request IDs
  - invalid priority values
  - invalid status values
- Export cleaned CSV data.
- Export data quality issue CSV.
- Generate a Markdown workflow report.
- Run locally without an API key.

## Why This Project

This MVP demonstrates how an AI engineering intern can turn a business need into working software:

1. Understand a non-technical workflow problem.
2. Build a small internal automation.
3. Process documents and structured data.
4. Review outputs for correctness and quality.
5. Produce shareable business reports.

The project uses simulated and sanitized data only. It does not include real clinical, patient, customer, or private business data.

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Run tests:

```bash
pytest
```

## Example Outputs

- `outputs/cleaned_requests.csv`
- `outputs/data_quality_issues.csv`
- `outputs/report.md`
- `outputs/requirements_import_ready.csv`
- `outputs/requirements_issues.csv`
- `outputs/requirements_report.md`

For a role-specific walkthrough, see [`docs/edm_requirement_support_demo.md`](docs/edm_requirement_support_demo.md).

Example report summary:

```text
Validated a simulated project requirement backlog, identified incomplete analysis and delivery
risks, generated an import-ready CSV, and produced a structured project report.
```

## Project Structure

```text
ai-business-workflow-automation-toolkit/
  README.md
  main.py
  requirements.txt
  pyproject.toml
  data/
    sample_documents/
      clinical_team_request_sample.txt
      operations_automation_sample.txt
      data_pipeline_note_sample.txt
    sample_requests.csv
    sample_requirements.csv
    requirements_template.csv
  docs/
    edm_requirement_support_demo.md
  outputs/
    cleaned_requests.csv
    data_quality_issues.csv
    report.md
  src/
    workflow_toolkit/
      cli.py
      csv_cleaner.py
      document_processor.py
      mock_ai.py
      models.py
      report_writer.py
      requirement_manager.py
      runner.py
  tests/
    test_csv_cleaner.py
```

## Resume Bullets

- Built a Python requirement workflow tool that validates project backlogs, identifies incomplete analysis, duplicate IDs, weak acceptance criteria, blocked and overdue requirements, and generates import-ready CSV and Markdown status reports.
- Translated a requirement-support workflow into deterministic automation covering data standardization, issue tracking, delivery-risk reporting, and preparation for tools such as DOORS or Codebeamer.

## Roadmap

- Add Streamlit UI for business stakeholders.
- Add OpenAI / DeepSeek / Qwen API client through environment variables.
- Add batch mode for multiple CSV files.
- Add simple RAG over business process notes.
- Add GitHub Actions test workflow.

## Notes

This project does not claim production clinical data processing, real patient data handling, or enterprise deployment. It is a practical MVP for demonstrating AI-assisted internal tool development.
