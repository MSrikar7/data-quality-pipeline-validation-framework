# Data Quality & Pipeline Validation Framework

This project demonstrates a reusable QA and UAT validation framework for analytical pipelines. It checks schema consistency, null rates, duplicate keys, anomaly values, and source-to-target reconciliation before data reaches reporting dashboards.

## Why this project matters

Dashboards are only trusted when the underlying data is reliable. This framework catches common data issues early so business users do not make decisions using incorrect or incomplete data.

## What this project includes

- Schema validation
- Null-rate monitoring
- Duplicate key checks
- Business rule checks
- Source-to-target reconciliation
- Markdown validation report output

## Tools used

Python, SQL, Pandas, ETL validation logic, QA and UAT process documentation

## How to run locally

```bash
pip install pandas
python src/validation_rules.py
```

The script writes a sample validation report to:

```text
reports/validation_report_sample.md
```

## Portfolio summary

Built a reusable data quality framework that validates pipeline outputs before dashboard refreshes. The framework improves trust in analytical reporting by identifying schema, completeness, duplication, and reconciliation issues early.
