import pandas as pd
import re

def extract_patterns(description: str):
    """
    Extracts structured fields from Goods Description.
    Returns a dict of extracted fields.
    """
    if not isinstance(description, str):
        return {
            "model_name": None,
            "capacity_spec": None,
            "material_type": None,
            "unit_price_usd_extracted": None
        }
        
    data = {
        "model_name": None,
        "capacity_spec": None,
        "material_type": None,
        "unit_price_usd_extracted": None
    }
    
    desc_upper = description.upper()
    
    # 1. Extract USD Price
    # Patterns: "USD 1.5", "USD 1.5/PC", "@ USD 2.00"
    price_pattern = r"USD\s*([\d\.]+)"
    price_match = re.search(price_pattern, desc_upper)
    if price_match:
        try:
            data["unit_price_usd_extracted"] = float(price_match.group(1))
        except ValueError:
            pass
            
    # 2. Extract Capacity
    # Patterns: "500ML", "1.5L", "10 INCH", "200 ML"
    # Regex looks for number followed optionally by space and then unit
    capacity_pattern = r"(\d+(?:\.\d+)?)\s*(ML|L|LITRE|LITER|OZ|INCH|MM|CM|KG|GM|GMS)(?![A-Z])"
    cap_match = re.search(capacity_pattern, desc_upper)
    if cap_match:
        data["capacity_spec"] = f"{cap_match.group(1)}{cap_match.group(2)}"
        
    # 3. Extract Material
    # Simple keyword search
    materials = ["BOROSILICATE", "GLASS", "WOOD", "STEEL", "PLASTIC", "CERAMIC", "PORCELAIN", "BONE CHINA", "MELAMINE", "IRON", "ALUMINUM", "COPPER"]
    for mat in materials:
        if mat in desc_upper:
            data["material_type"] = mat
            break # Take the first match (priority order in list matters)
            
    # 4. Extract Model (Heuristic)
    # Look for "MODEL" followed by something
    model_pattern = r"MODEL\s*[:\-]?\s*([A-Z0-9\-]+)"
    model_match = re.search(model_pattern, desc_upper)
    if model_match:
        data["model_name"] = model_match.group(1)
        
    return data

def parse_descriptions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Applies extraction to the dataframe.
    """
    df = df.copy()
    if "Goods Description" not in df.columns:
        return df
        
    # Apply extraction
    print("Parsing Goods Descriptions...")
    extracted = df["Goods Description"].apply(extract_patterns)
    
    # Convert list of dicts to DataFrame columns
    extracted_df = pd.DataFrame(extracted.tolist(), index=df.index)
    
    # Join with original
    df = pd.concat([df, extracted_df], axis=1)
    
    return df
