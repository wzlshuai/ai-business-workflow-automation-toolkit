# EDM Requirement Support Demo

This demo shows how a small Python tool can support a project requirement workflow before records are uploaded to DOORS, Codebeamer, or another requirement management platform.

## Business Problem

Project requirements often arrive from meetings, email, spreadsheets, and technical discussions. Before upload, the project team needs to identify:

- missing owners or acceptance criteria
- duplicate requirement IDs
- requirements that still need analysis or clarification
- blocked or overdue items
- invalid statuses, priorities, or dates

Manual review is repetitive and easy to miss. This toolkit automates the first validation pass and produces artifacts that a project coordinator can review.

## Demo Workflow

1. Copy new records into `data/requirements_template.csv`.
2. Run `python main.py`.
3. Review `outputs/requirements_issues.csv`.
4. Clarify incomplete items with the project or system engineering team.
5. Review `outputs/requirements_import_ready.csv`.
6. Upload approved records to the target requirement management tool.
7. Share `outputs/requirements_report.md` during the project status review.

## Output Mapping

| Output | Project use |
|---|---|
| `requirements_import_ready.csv` | Standardized records for import review |
| `requirements_issues.csv` | Follow-up list for missing, duplicate, invalid, blocked, or overdue records |
| `requirements_report.md` | Status summary for project communication and weekly reporting |

## What I Implemented

- Defined a structured requirement data model.
- Added deterministic validation rules and normalization.
- Added import-readiness classification.
- Added status, priority, blocked, overdue, and incomplete-analysis summaries.
- Added automated tests for valid, incomplete, overdue, and duplicate requirements.
- Kept all example data simulated and sanitized.

## Interview Demo Script

> I noticed that the position involves uploading requirements, finding requirements that have not been fully analyzed, generating reports, and using scripts to improve efficiency. I therefore extended an existing Python workflow project into a requirement-support tool. It does not pretend to replace DOORS or Codebeamer. It performs the repetitive preparation work before upload: standardizing fields, identifying incomplete analysis and duplicate IDs, checking acceptance criteria and dates, and producing a review report. The sample contains five simulated requirements; two pass the import-readiness check and three are automatically routed for follow-up.

## Honest Scope

This is a portfolio MVP, not a production integration. It does not connect to a real Bosch system and does not claim practical DOORS or Codebeamer administration experience. The value demonstrated is requirement data processing, workflow understanding, automation, documentation, and careful issue tracking.
