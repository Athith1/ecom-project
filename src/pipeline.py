import numpy as np
import pandas as pd


def load_and_clean(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df = df.drop_duplicates().copy()

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["delivered_date"] = pd.to_datetime(df["delivered_date"], errors="coerce")
    df = df.dropna(subset=["order_date", "order_id", "customer_id"])

    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce").fillna(0.0)
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["delivery_lag_days"] = (df["delivered_date"] - df["order_date"]).dt.days
    df["is_late"] = (df["delivery_lag_days"] > 5).astype(int)
    return df


def compute_kpis(df: pd.DataFrame) -> dict:
    total_rev = float(df["revenue"].sum())
    orders = int(df["order_id"].nunique())
    aov = total_rev / orders if orders else 0.0
    late_rate = float(df["is_late"].mean() * 100) if len(df) else 0.0

    by_cat = (
        df.groupby("category", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            revenue=("revenue", "sum"),
            late_pct=("is_late", lambda s: round(float(s.mean() * 100), 2)),
        )
        .sort_values("revenue", ascending=False)
    )

    by_cat["cum_rev_pct"] = (
        (by_cat["revenue"].cumsum() / total_rev * 100).round(2) if total_rev else 0.0
    )

    return {
        "total_revenue": round(total_rev, 2),
        "orders": orders,
        "aov": round(aov, 2),
        "late_delivery_pct": round(late_rate, 2),
        "top_categories": by_cat.head(10),
    }


def rfm_segments(df: pd.DataFrame, snapshot_date: str) -> pd.DataFrame:
    snap = pd.to_datetime(snapshot_date)
    rfm = df.groupby("customer_id", as_index=False).agg(
        recency=("order_date", lambda s: (snap - s.max()).days),
        frequency=("order_id", "nunique"),
        monetary=("revenue", "sum"),
    )
    rfm["r_score"] = pd.qcut(rfm["recency"], 4, labels=[4, 3, 2, 1], duplicates="drop")
    rfm["f_score"] = pd.qcut(
        rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]
    )
    rfm["m_score"] = pd.qcut(
        rfm["monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]
    )
    rfm["rfm_score"] = (
        rfm["r_score"].astype(str)
        + rfm["f_score"].astype(str)
        + rfm["m_score"].astype(str)
    )
    return rfm


if __name__ == "__main__":
    sample = pd.DataFrame({
        "order_id": [1, 2, 3, 4, 5],
        "customer_id": ["C1", "C2", "C1", "C3", "C4"],
        "category": ["Electronics", "Home", "Electronics", "Fashion", "Home"],
        "order_date": [
            "2026-01-05",
            "2026-01-12",
            "2026-02-02",
            "2026-02-14",
            "2026-02-20",
        ],
        "delivered_date": [
            "2026-01-08",
            "2026-01-22",
            "2026-02-05",
            "2026-02-17",
            "2026-03-02",
        ],
        "revenue": [1200, 450, 800, 300, np.nan],
    })
    sample.to_csv("/tmp/sample_orders.csv", index=False)
    cleaned = load_and_clean("/tmp/sample_orders.csv")
    kpis = compute_kpis(cleaned)
    print({k: v for k, v in kpis.items() if k != "top_categories"})
    print(kpis["top_categories"].to_string(index=False))
    print(rfm_segments(cleaned, "2026-03-10").to_string(index=False))