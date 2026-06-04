# AI Business Workflow Automation Toolkit

A lightweight AI-assisted business workflow automation toolkit for document summarization, CSV cleaning, and Markdown report generation.

This project is designed as a portfolio MVP for AI Engineering Intern roles where the work involves using AI coding tools to build real internal tools, automations, and prototypes for business teams.

## Features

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
python main.py --documents data/sample_documents --csv-input data/sample_requests.csv --cleaned-csv outputs/cleaned_requests.csv --issues-csv outputs/data_quality_issues.csv --report outputs/report.md
```

Run tests:

```bash
pytest
```

## Example Outputs

- `outputs/cleaned_requests.csv`
- `outputs/data_quality_issues.csv`
- `outputs/report.md`

Example report summary:

```text
Processed simulated business documents, extracted action items, detected CSV quality issues,
and generated a workflow report for business stakeholders.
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
      runner.py
  tests/
    test_csv_cleaner.py
```

## Resume Bullets

- Built a lightweight AI-assisted business workflow automation toolkit in Python, supporting simulated document summarization, action item extraction, CSV data quality checks, and Markdown report generation for internal business workflows.
- Implemented offline mock AI logic and deterministic CSV validation to demonstrate how AI coding tools can help deliver business-facing internal tools without relying on real private data or API keys.

## Roadmap

- Add Streamlit UI for business stakeholders.
- Add OpenAI / DeepSeek / Qwen API client through environment variables.
- Add batch mode for multiple CSV files.
- Add simple RAG over business process notes.
- Add GitHub Actions test workflow.

## Notes

This project does not claim production clinical data processing, real patient data handling, or enterprise deployment. It is a practical MVP for demonstrating AI-assisted internal tool development.

