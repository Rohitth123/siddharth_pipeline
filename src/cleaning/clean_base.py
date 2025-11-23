import pandas as pd
import numpy as np

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Basic cleaning of the trade dataframe.
    - Converts dates
    - Handles numeric columns
    - Cleans string columns
    """
    # Copy to avoid SettingWithCopy warnings
    df = df.copy()
    
    # 1. Date Conversion
    # Assuming format dd/mm/yyyy or similar. 'dayfirst=True' is safer for international data.
    if "Date of Shipment" in df.columns:
        df["date_of_shipment"] = pd.to_datetime(df["Date of Shipment"], errors="coerce", dayfirst=True)
        df["year"] = df["date_of_shipment"].dt.year
        df["month"] = df["date_of_shipment"].dt.month
        df["quarter"] = df["date_of_shipment"].dt.quarter
    
    # 2. Numeric Conversion
    # Fill NaN with 0 for value columns, but maybe keep NaN for Quantity if it's truly missing?
    # For this assignment, 0 is a safe default for calculation.
    numeric_cols = ["Total Value (INR)", "Duty Paid (INR)", "Quantity", "Unit Price (USD)"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
            
    # 3. String Cleaning
    # Ensure descriptions are uppercase and stripped of whitespace
    str_cols = ["Goods Description", "Unit", "HSN Description", "Supplier Name", "HSN Code"]
    for col in str_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.upper()
            # Replace 'NAN' string with empty string if it happened during conversion
            df[col] = df[col].replace('NAN', '')
            
    return df
