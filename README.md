# E-Commerce Delivery & Customer Analytics

Python-only end-to-end analytics pipeline for order KPIs, RFM customer segmentation, and hypothesis testing on delivery delays vs. low ratings.

## Folder Structure
- `data/` — Input datasets (currently validated with sample data)
- `src/pipeline.py` — Data cleaning, KPI calculation, Pareto category share, RFM segments
- `src/hypothesis_test.py` — Mann-Whitney U test, Chi-square test, Cramér's V
- `outputs/summary_report.md` — Run summary and findings

## How to Run
```bash
python3 src/pipeline.py
python3 src/hypothesis_test.py

## Amazon Ad Campaign SQL Analytics

- **Source:** `data/Amazon_campaign.xlsx` loaded into SQLite (`outputs/amazon_analytics.db`, table `ad_campaigns`) via `src/load_campaign_sql.py`.
- **Queries:** Executed via `src/campaign_sql_queries.py`, with full results saved to `outputs/campaign_sql_results.txt`.
- **Highlights:** Tracked channel ROI, company performance, and customer segment/location breakdowns documented in `outputs/summary_report.md`.