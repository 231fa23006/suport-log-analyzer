# Support Log Analyzer

A small tool that mimics L2 support triage: it parses application logs, stores them in SQL (SQLite), classifies each failure as user error, configuration, integration issue, or possible code/product defect, and prints a summary report.

## Run
```bash
python main.py sample_data/app.log
pytest
```

## Sample output
Run it and paste your real output here.

## Ideas to extend
- Parse real ELK/Splunk exports
- Generate a Jira-style bug write-up automatically
- Add a REST endpoint with FastAPI
