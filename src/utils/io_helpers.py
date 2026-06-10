import os
import pandas as pd

def read_csv(path):
    """Read a CSV file safely."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    return pd.read_csv(path)

def write_csv(df, path):
    """Write a DataFrame to CSV."""
    df.to_csv(path, index=False)
