import pandas as pd
from sqlalchemy import create_engine, text
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def get_db_engine():
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    dbname = os.getenv("DB_NAME", "trade_analysis")
    
    # Using mysqlclient (default for mysql://)
    # If you get "No module named MySQLdb", install mysqlclient: pip install mysqlclient
    db_url = f"mysql://{user}:{password}@{host}:{port}/{dbname}"
    
    print(f"Connecting to DB: {host}:{port}/{dbname} as {user}")
    engine = create_engine(db_url)
    return engine

def create_database_if_not_exists():
    # Connect to default 'mysql' or no DB to create the target DB
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    dbname = os.getenv("DB_NAME", "trade_analysis")
    
    # Connect without DB selected to create it
    # Note: This might fail if the user doesn't have permission to create DBs
    root_url = f"mysql://{user}:{password}@{host}:{port}"
    engine = create_engine(root_url)
    
    try:
        with engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {dbname}"))
            print(f"Database '{dbname}' ensured.")
    except Exception as e:
        print(f"Could not create database (might already exist or permission denied): {e}")

def load_data_to_db(df: pd.DataFrame, table_name: str = "shipments"):
    create_database_if_not_exists()
    engine = get_db_engine()
    
    print(f"Loading {len(df)} rows to table '{table_name}'...")
    # chunksize is important for large datasets
    # dtype parameter can be used to specify types if needed
    df.to_sql(table_name, engine, if_exists="replace", index=False, chunksize=1000)
    print("Data loaded successfully.")
