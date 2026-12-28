# E-Commerce Delivery & Rating Analysis

## Scripts Run
- `src/pipeline.py`: Cleaned order data, computed KPIs, and generated RFM segments.
- `src/hypothesis_test.py`: Ran Mann-Whitney U and Chi-square tests on late delivery vs. low ratings.

## Key Results (Sample Run)
- Chi-square p-value: `2.217e-29` (statistically significant)
- Cramér's V: `0.3559` (moderate-to-strong association)
- Chart exported: outputs/delivery_rating_chart.png (On-Time 15.3% vs. Late 50.8% low ratings)

## Next Action
- Replace sample data with a real CSV in `data/` and export charts into `outputs/`.

## Amazon Ad Campaign SQL Analytics

Source: `data/Amazon_campaign.xlsx` loaded into SQLite (`outputs/amazon_analytics.db`, table `ad_campaigns`) via `src/load_campaign_sql.py` and queried via `src/campaign_sql_queries.py`. Full output saved in `outputs/campaign_sql_results.txt`.

### Key Findings
- **Top Channel by ROI:** Instagram (5.37 avg ROI, 8.23% avg conversion rate, lowest total acquisition cost at 1,842,951.0 across 146 campaigns), followed by Facebook (5.13 avg ROI, 7.77% conversion rate).
- **Company Performance:** Puma leads in avg ROI (5.13), followed by The north face (5.10). Nike leads in CTR (10.22%) and avg engagement score (5.72).
- **Top Segment & Location:** Techie in Kolkata (5.56 avg ROI, 7.85% conv.), Fitness freak in Indore (5.52 avg ROI, 7.20% conv.), and Stylist in Delhi (5.40 avg ROI, 8.95% conv.). Fitness freak in Mumbai achieved the highest conversion rate (9.21%) in the top 10.