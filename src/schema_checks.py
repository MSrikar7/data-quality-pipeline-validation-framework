from typing import Dict, List
import pandas as pd

EXPECTED_SCHEMA: Dict[str, str] = {
    "order_id": "object",
    "order_date": "object",
    "customer_id": "object",
    "region": "object",
    "revenue": "float64",
    "source_system": "object",
}

def check_required_columns(df: pd.DataFrame) -> List[str]:
    return [column for column in EXPECTED_SCHEMA if column not in df.columns]

def check_unexpected_columns(df: pd.DataFrame) -> List[str]:
    return [column for column in df.columns if column not in EXPECTED_SCHEMA]
