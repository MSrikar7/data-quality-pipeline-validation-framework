from pathlib import Path
import pandas as pd

from schema_checks import check_required_columns, check_unexpected_columns
from null_rate_monitor import calculate_null_rates, columns_above_threshold
from reconciliation import reconcile_row_counts, reconcile_revenue

DATA_PATH = Path("data/sample_orders.csv")
REPORT_PATH = Path("reports/validation_report_sample.md")

def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Missing file: {DATA_PATH}")
    return pd.read_csv(DATA_PATH)

def run_business_rule_checks(df: pd.DataFrame) -> dict:
    checks = {
        "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
        "negative_revenue_rows": int((df["revenue"] < 0).sum()),
        "blank_customer_ids": int(df["customer_id"].fillna("").eq("").sum()),
        "blank_regions": int(df["region"].fillna("").eq("").sum()),
    }

    checks["status"] = "PASS" if all(value == 0 for key, value in checks.items()) else "FAIL"
    return checks

def write_report(results: dict) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Data Quality Validation Report",
        "",
        "## Summary",
        f"- Overall status: **{results['overall_status']}**",
        f"- Records checked: **{results['record_count']}**",
        "",
        "## Schema Checks",
        f"- Missing columns: {results['missing_columns']}",
        f"- Unexpected columns: {results['unexpected_columns']}",
        "",
        "## Null Rate Monitoring",
    ]

    for column, rate in results["null_rates"].items():
        lines.append(f"- {column}: {rate}%")

    lines.extend([
        "",
        f"Columns above null threshold: {results['columns_above_null_threshold']}",
        "",
        "## Business Rule Checks",
    ])

    for rule, value in results["business_rules"].items():
        lines.append(f"- {rule}: {value}")

    lines.extend([
        "",
        "## Reconciliation Checks",
        f"- Row count reconciliation: {results['row_count_reconciliation']}",
        f"- Revenue reconciliation: {results['revenue_reconciliation']}",
    ])

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

def main() -> None:
    df = load_data()

    # Simulated target table after a pipeline load.
    target_df = df[df["revenue"] >= 0].copy()

    missing_columns = check_required_columns(df)
    unexpected_columns = check_unexpected_columns(df)
    null_rates = calculate_null_rates(df)
    high_null_columns = columns_above_threshold(null_rates, threshold=5.0)
    business_rules = run_business_rule_checks(df)
    row_recon = reconcile_row_counts(df, target_df)
    revenue_recon = reconcile_revenue(df, target_df)

    failures = [
        bool(missing_columns),
        business_rules["status"] == "FAIL",
        row_recon["status"] == "FAIL",
        revenue_recon["status"] == "FAIL",
    ]

    results = {
        "overall_status": "FAIL" if any(failures) else "PASS",
        "record_count": len(df),
        "missing_columns": missing_columns,
        "unexpected_columns": unexpected_columns,
        "null_rates": null_rates,
        "columns_above_null_threshold": high_null_columns,
        "business_rules": business_rules,
        "row_count_reconciliation": row_recon,
        "revenue_reconciliation": revenue_recon,
    }

    write_report(results)
    print(f"Validation complete. Report written to {REPORT_PATH}")

if __name__ == "__main__":
    main()
