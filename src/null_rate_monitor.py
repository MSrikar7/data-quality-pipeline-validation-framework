from typing import Dict
import pandas as pd

def calculate_null_rates(df: pd.DataFrame) -> Dict[str, float]:
    return (df.isna().mean() * 100).round(2).to_dict()

def columns_above_threshold(null_rates: Dict[str, float], threshold: float = 5.0) -> Dict[str, float]:
    return {column: rate for column, rate in null_rates.items() if rate > threshold}
