"""Step 13: charts for the Findings section of the README.

Uses the outputs from 12_analyze.py and saves 3 PNGs into results/figures/."""
import json

import matplotlib
matplotlib.use("Agg")  # don't try to open a window, just save the files
import matplotlib.pyplot as plt
import pandas as pd

from utils import ROOT

A = ROOT / "results" / "analysis"
FIG = ROOT / "results" / "figures"


if __name__ == "__main__":
    FIG.mkdir(parents=True, exist_ok=True)
    w = pd.read_csv(A / "county_changes.csv", dtype={"fips": str})
    s = json.loads((A / "summary.json").read_text())

    # fig 1: price-to-income before vs after, one dot per county
    # anything above the dashed line got less affordable
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(w["price_to_income_1"], w["price_to_income_2"], s=6, alpha=0.4)
    top = max(w["price_to_income_1"].max(), w["price_to_income_2"].max()) * 1.05
    ax.plot([0, top], [0, top], color="black", lw=1, ls="--", label="no change")
    share_rose = s["rq1"]["share_counties_pti_rose"]
    ax.set(xlim=(0, top), ylim=(0, top),
           xlabel="Price-to-income, 2015-2019",
           ylabel="Price-to-income, 2020-2024",
           title=f"{share_rose:.0%} of counties became less affordable")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "fig1_pti_scatter.png", dpi=150)
    plt.close(fig)

    # fig 2: top 15 states by median change in price-to-income
    st = pd.read_csv(A / "state_changes.csv").head(15).iloc[::-1]  # reversed so the biggest bar is at the top
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.barh(st["state_abbr"], st["median_d_pti"])
    ax.set(xlabel="Median change in price-to-income (2020-2024 minus 2015-2019)",
           title="States with the largest affordability losses")
    fig.tight_layout()
    fig.savefig(FIG / "fig2_state_change.png", dpi=150)
    plt.close(fig)

    # fig 3 (RQ4): split the payment-to-income increase into the price part and the rate part
    r4 = s["rq4"]
    labels = ["Prices vs incomes", "Mortgage rates"]
    values = [100 * r4["median_part_from_price_income"], 100 * r4["median_part_from_rate"]]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(labels, values)
    ax.axhline(0, color="black", lw=0.8)
    ax.set(ylabel="Median change (percentage points of income)",
           title="What drove the change in mortgage payment burden")
    fig.tight_layout()
    fig.savefig(FIG / "fig3_rq4_decomposition.png", dpi=150)
    plt.close(fig)

    print("figures written to", FIG.relative_to(ROOT))