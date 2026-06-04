# AI Business Workflow Automation Report

## Document Processing

- Processed documents: 3

### Document 1: data\sample_documents\clinical_team_request_sample.txt

- Summary: Clinical operations team request
- Risk flags: Incomplete information

Action items:

- Schedule follow-up with the relevant owner.
- Review missing or incomplete fields before final submission.

### Document 2: data\sample_documents\data_pipeline_note_sample.txt

- Summary: Real-world data analysis support request
- Risk flags: Incomplete information

Action items:

- Review missing or incomplete fields before final submission.

### Document 3: data\sample_documents\operations_automation_sample.txt

- Summary: Operations team automation request
- Risk flags: High priority request

Action items:

- Escalate the request as high priority.
- Check whether the manual step can be automated.

## CSV Data Quality

- Source: data\sample_requests.csv
- Total rows: 6
- Cleaned rows: 6
- Issue count: 6

### Issues

- Row 3, `owner`: missing_value (empty) -> Fill the required field: owner.
- Row 4, `priority`: invalid_priority (urgent) -> Use one of: low, medium, high.
- Row 4, `status`: invalid_status (open) -> Use one of: new, in_progress, done, blocked.
- Row 5, `request_id`: duplicate_id (REQ-003) -> Merge duplicate requests or assign a unique request_id.
- Row 6, `department`: missing_value (empty) -> Fill the required field: department.
- Row 7, `status`: missing_value (empty) -> Fill the required field: status.

## Notes

All sample data is simulated and sanitized. This project demonstrates business workflow automation without using private or clinical data.
