import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


def run_delivery_rating_tests(df: pd.DataFrame) -> dict:
    data = df[["is_late", "rating"]].dropna().copy()
    data["is_late"] = data["is_late"].astype(int)
    data["is_low_rating"] = (data["rating"] <= 2).astype(int)

    late_ratings = data.loc[data["is_late"] == 1, "rating"]
    ontime_ratings = data.loc[data["is_late"] == 0, "rating"]

    u_stat, u_pvalue = stats.mannwhitneyu(
        late_ratings, ontime_ratings, alternative="less"
    )
    n1, n2 = len(late_ratings), len(ontime_ratings)
    rank_biserial = 1 - (2 * u_stat) / (n1 * n2)

    contingency = pd.crosstab(data["is_late"], data["is_low_rating"])
    chi2_stat, chi2_pvalue, dof, _ = stats.chi2_contingency(contingency)
    n_total = contingency.to_numpy().sum()
    min_dim = min(contingency.shape) - 1
    cramers_v = np.sqrt(chi2_stat / (n_total * min_dim)) if min_dim > 0 else 0.0

    low_rate_late = data.loc[data["is_late"] == 1, "is_low_rating"].mean() * 100
    low_rate_ontime = data.loc[data["is_late"] == 0, "is_low_rating"].mean() * 100

    return {
        "n_late": n1,
        "n_ontime": n2,
        "median_rating_late": float(late_ratings.median()),
        "median_rating_ontime": float(ontime_ratings.median()),
        "mannwhitney_u": float(u_stat),
        "mannwhitney_p": float(u_pvalue),
        "rank_biserial_r": round(float(rank_biserial), 4),
        "low_rating_pct_late": round(float(low_rate_late), 2),
        "low_rating_pct_ontime": round(float(low_rate_ontime), 2),
        "chi2_stat": float(chi2_stat),
        "chi2_p": float(chi2_pvalue),
        "cramers_v": round(float(cramers_v), 4),
    }


def save_stats_barchart(results: dict, out_path: str = "outputs/delivery_rating_chart.png") -> None:
    labels = ["On-Time Delivery", "Late Delivery"]
    values = [results["low_rating_pct_ontime"], results["low_rating_pct_late"]]
    colors = ["#2E86AB", "#E63946"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, values, color=colors, width=0.5)

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.2,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold",
        )

    ax.set_ylim(0, max(values) + 12)
    ax.set_ylabel("Low Ratings (1-2 Stars) %")
    ax.set_title(
        f"Low Rating Share by Delivery Status\n"
        f"(Chi-square p = {results['chi2_p']:.2e}, Cramér's V = {results['cramers_v']})"
    )
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    sample = pd.DataFrame({
        "is_late": np.concatenate([np.ones(250), np.zeros(750)]),
        "rating": np.concatenate([
            rng.choice([1, 2, 3, 4, 5], size=250, p=[0.28, 0.22, 0.20, 0.18, 0.12]),
            rng.choice([1, 2, 3, 4, 5], size=750, p=[0.06, 0.08, 0.16, 0.30, 0.40]),
        ]),
    })
    results = run_delivery_rating_tests(sample)
    for k, v in results.items():
        print(f"{k}: {v}")
    save_stats_barchart(results)
    print("Saved chart to outputs/delivery_rating_chart.png")