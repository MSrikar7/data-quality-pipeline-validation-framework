# QA and UAT Process

## Validation stages

1. Schema validation
2. Null-rate monitoring
3. Duplicate key checks
4. Business rule checks
5. Source-to-target reconciliation
6. Dashboard refresh approval

## Example acceptance criteria

- No missing required columns
- Duplicate order IDs must equal zero
- Negative revenue rows must equal zero
- Source and target row counts must reconcile
- Revenue totals must reconcile between source and target

## Why this matters

This process prevents incorrect pipeline outputs from reaching executive dashboards. It also makes data quality checks repeatable and easier to hand off to other analysts or engineers.
