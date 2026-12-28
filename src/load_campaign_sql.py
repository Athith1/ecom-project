import sqlite3
from pathlib import Path
import pandas as pd

EXCEL_PATH = Path("data/Amazon_campaign.xlsx")
DB_PATH = Path("outputs/amazon_analytics.db")


def main() -> None:
    df = pd.read_excel(EXCEL_PATH, engine="openpyxl")
    df.columns = [
        str(c).strip().lower().replace(" ", "_").replace("-", "_")
        for c in df.columns
    ]
    drop_cols = [c for c in df.columns if c.startswith("unnamed:")]
    if drop_cols:
        df = df.drop(columns=drop_cols)

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        df.to_sql("ad_campaigns", conn, if_exists="replace", index=False)
        row_count = pd.read_sql("SELECT COUNT(*) AS cnt FROM ad_campaigns;", conn).iloc[0, 0]
        print(f"Loaded 'ad_campaigns' table: {row_count} rows")
        print("Columns:", df.columns.tolist())
    finally:
        conn.close()


if __name__ == "__main__":
    main()