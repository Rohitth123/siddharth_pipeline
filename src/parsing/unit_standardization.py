import pandas as pd

UNIT_MAP = {
    "PCS": "PCS", "PC": "PCS", "NOS": "PCS", "PIECES": "PCS", "PIECE": "PCS", "NUMBER": "PCS", "NUMBERS": "PCS",
    "KG": "KG", "KGS": "KG", "KILOGRAM": "KG", "KILOGRAMS": "KG",
    "MT": "MT", "METRIC TON": "MT", "TONS": "MT",
    "SET": "SET", "SETS": "SET",
    "DOZ": "DOZ", "DOZEN": "DOZ",
    "BOX": "BOX", "BOXES": "BOX",
    "CTN": "CTN", "CARTON": "CTN",
    "MTR": "MTR", "METER": "MTR",
    "SQM": "SQM", "SQ MTR": "SQM"
}

def standardize_units(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes the 'Unit' column.
    """
    df = df.copy()
    if "Unit" not in df.columns:
        return df
        
    def map_unit(u):
        if not isinstance(u, str):
            return "UNKNOWN"
        u_clean = u.strip().upper()
        return UNIT_MAP.get(u_clean, u_clean) # Fallback to original if not found
        
    df["unit_standardized"] = df["Unit"].apply(map_unit)
    return df
