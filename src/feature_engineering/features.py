import pandas as pd
import numpy as np

def assign_category(row):
    desc = f"{str(row.get('Goods Description', ''))} {str(row.get('HSN Description', ''))}".upper()

    if "GLASS" in desc:
        return "Glass"
    if "WOOD" in desc or "WOODEN" in desc:
        return "Wooden"
    if "STEEL" in desc or "SS" in desc or "IRON" in desc:
        return "Steel/Metal"
    if "PLASTIC" in desc:
        return "Plastic"
    if "CERAMIC" in desc or "PORCELAIN" in desc:
        return "Ceramic"
    return "Others"

def assign_subcategory(row):
    cat = row["category"]
    desc = f"{str(row.get('Goods Description', ''))} {str(row.get('HSN Description', ''))}".upper()

    if cat == "Glass":
        if "BOROSILICATE" in desc:
            return "Borosilicate"
        if "OPAL" in desc or "OPALWARE" in desc:
            return "Opalware"
    if cat == "Wooden":
        if "SPOON" in desc:
            return "Spoon"
        if "FORK" in desc:
            return "Fork"
    return "Others"

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Computes additional features:
    - Grand Total
    - Landed Cost Per Unit
    - Category / Sub-Category
    """
    df = df.copy()
    
    # 1. Grand Total
    # Ensure columns exist and are numeric (handled in cleaning, but double check)
    if "Total Value (INR)" in df.columns and "Duty Paid (INR)" in df.columns:
        df["grand_total_inr"] = df["Total Value (INR)"] + df["Duty Paid (INR)"]
    else:
        df["grand_total_inr"] = 0
        
    # 2. Landed Cost Per Unit
    # Avoid division by zero
    if "Quantity" in df.columns:
        df["landed_cost_per_unit"] = df.apply(
            lambda row: row["grand_total_inr"] / row["Quantity"]
            if row["Quantity"] and row["Quantity"] > 0 else 0,
            axis=1
        )
        
    # 3. Categories
    print("Assigning Categories...")
    df["category"] = df.apply(assign_category, axis=1)
    df["sub_category"] = df.apply(assign_subcategory, axis=1)
    
    return df
