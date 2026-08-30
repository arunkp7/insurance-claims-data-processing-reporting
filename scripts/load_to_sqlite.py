import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "insurance_claims.db"
DATA_DIR = BASE_DIR / "data" / "processed"

TABLES = {
    "customers_clean.csv": "customers",
    "policies_clean.csv": "policies",
    "claims_clean.csv": "claims",
    "payments_clean.csv": "payments",
}


def main():
    conn = sqlite3.connect(DB_PATH)

    for csv_file, table_name in TABLES.items():
        file_path = DATA_DIR / csv_file

        df = pd.read_csv(file_path)

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"{table_name}: {len(df)} rows loaded")

    conn.close()
    print("\nData loading completed.")


if __name__ == "__main__":
    main()