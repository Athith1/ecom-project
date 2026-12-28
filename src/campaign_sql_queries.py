import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path("outputs/amazon_analytics.db")

QUERIES = {
    "top_channels_by_roi": """
        SELECT
            channel_used,
            COUNT(*) AS campaigns,
            ROUND(AVG(roi), 2) AS avg_roi,
            ROUND(AVG(conversion_rate) * 100, 2) AS avg_conv_pct,
            ROUND(SUM(acquisition_cost), 2) AS total_acq_cost
        FROM ad_campaigns
        GROUP BY channel_used
        ORDER BY avg_roi DESC;
    """,
    "company_performance": """
        SELECT
            company,
            COUNT(*) AS campaigns,
            ROUND(AVG(roi), 2) AS avg_roi,
            ROUND(SUM(clicks) * 100.0 / NULLIF(SUM(impressions), 0), 2) AS ctr_pct,
            ROUND(AVG(engagement_score), 2) AS avg_engagement
        FROM ad_campaigns
        GROUP BY company
        ORDER BY avg_roi DESC;
    """,
    "top_segment_location": """
        SELECT
            customer_segment,
            location,
            ROUND(AVG(roi), 2) AS avg_roi,
            ROUND(AVG(conversion_rate) * 100, 2) AS avg_conv_pct
        FROM ad_campaigns
        GROUP BY customer_segment, location
        ORDER BY avg_roi DESC
        LIMIT 10;
    """,
}


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        for name, sql in QUERIES.items():
            print(f"\n=== {name} ===")
            df = pd.read_sql(sql, conn)
            print(df.to_string(index=False))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
