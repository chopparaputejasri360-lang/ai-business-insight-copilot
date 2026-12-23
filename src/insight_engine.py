"""Reusable business insight engine for CSV analytics."""
from pathlib import Path
import pandas as pd

def analyse_csv(path):
    df=pd.read_csv(path)
    numeric=df.select_dtypes(include="number")
    return {
        "rows": len(df),
        "columns": list(df.columns),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_totals": {c: float(numeric[c].sum()) for c in numeric.columns},
        "numeric_averages": {c: float(numeric[c].mean()) for c in numeric.columns},
    }

if __name__=="__main__":
    import json,sys
    print(json.dumps(analyse_csv(sys.argv[1]),indent=2))
