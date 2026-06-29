import pandas as pd

def reconcile_row_counts(source_df: pd.DataFrame, target_df: pd.DataFrame) -> dict:
    source_count = len(source_df)
    target_count = len(target_df)
    return {
        "source_count": source_count,
        "target_count": target_count,
        "difference": source_count - target_count,
        "status": "PASS" if source_count == target_count else "FAIL",
    }

def reconcile_revenue(source_df: pd.DataFrame, target_df: pd.DataFrame) -> dict:
    source_revenue = round(source_df["revenue"].sum(), 2)
    target_revenue = round(target_df["revenue"].sum(), 2)
    return {
        "source_revenue": source_revenue,
        "target_revenue": target_revenue,
        "difference": round(source_revenue - target_revenue, 2),
        "status": "PASS" if source_revenue == target_revenue else "FAIL",
    }
