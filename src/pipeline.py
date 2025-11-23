import pandas as pd
import os
import sys

# Add src to path to allow imports if running from this file directly
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.cleaning.clean_base import clean_dataframe
from src.parsing.parse_goods_description import parse_descriptions
from src.parsing.unit_standardization import standardize_units
from src.feature_engineering.features import engineer_features
from src.db.load_to_db import load_data_to_db

def run_pipeline(input_file: str):
    print(f"Starting pipeline for {input_file}...")
    
    # 1. Load
    try:
        if input_file.endswith('.csv'):
            df = pd.read_csv(input_file)
        else:
            df = pd.read_excel(input_file)
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    print(f"Loaded {len(df)} rows.")
    
    # 2. Clean
    print("Cleaning data...")
    df = clean_dataframe(df)
    
    # 3. Parse
    print("Parsing descriptions...")
    df = parse_descriptions(df)
    
    # 4. Standardize Units
    print("Standardizing units...")
    df = standardize_units(df)
    
    # 5. Feature Engineering
    print("Engineering features...")
    df = engineer_features(df)
    
    # 6. Save Processed
    processed_dir = os.path.join(os.path.dirname(input_file), '../processed')
    os.makedirs(processed_dir, exist_ok=True)
    output_file = os.path.join(processed_dir, 'trade_cleaned.csv')
    
    print(f"Saving processed data to {output_file}...")
    df.to_csv(output_file, index=False)
    
    # 7. Load to DB
    print("Loading to Database...")
    try:
        load_data_to_db(df)
    except Exception as e:
        print(f"Error loading to DB: {e}")
        print("Please check your DB credentials in .env or environment variables.")

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    # Find input file
    # Go up one level from src/pipeline.py to get to root, then data/raw
    raw_dir = os.path.join(os.path.dirname(__file__), '../data/raw')
    
    if not os.path.exists(raw_dir):
        print(f"Directory not found: {raw_dir}")
        sys.exit(1)
        
    files = [f for f in os.listdir(raw_dir) if f.endswith('.csv') or f.endswith('.xlsx')]
    
    if not files:
        print("No input file found in data/raw/. Please place your data file there.")
    else:
        # Use the first file found
        run_pipeline(os.path.join(raw_dir, files[0]))
