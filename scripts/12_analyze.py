import json

import pandas as pd
import statsmodels.formula.api as smf

from utils import PROCESSED, ROOT, ensure_dirs

OUT = ROOT / "results" / "analysis"
P1, P2 = "2015-2019", "2020-2024"
DOWN_PAYMENT, TERM_MONTHS = 0.20, 360

REGION = {
    "Northeast": "CT ME MA NH RI VT NJ NY PA",
    "Midwest": "IL IN MI OH WI IA KS MN MO NE ND SD",
    "South": "DE DC FL GA MD NC SC VA WV AL KY MS TN AR LA OK TX",
    "West": "AZ CO ID MT NV NM UT WY AK CA HI OR WA",
}
STATE_TO_REGION = {s: r for r, states in REGION.items() for s in states.split()}


def annual_payment(price, rate_pct):
    loan, r = price * (1 - DOWN_PAYMENT), rate_pct / 100 / 12
    return 12 * loan * r / (1 - (1 + r) ** -TERM_MONTHS)


if __name__ == "__main__":
    ensure_dirs()
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PROCESSED / "county_period.csv", dtype={"fips": str})

    vals = ["population", "median_hh_income_2024usd", "zhvi_2024usd", "unemp_rate", "renter_share",
            "mortgage_rate", "price_to_income", "payment_to_income"]
    w = df.pivot(index="fips", columns="period", values=vals)
    w.columns = [f"{v}_{1 if p == P1 else 2}" for v, p in w.columns]
    w = w.join(df.drop_duplicates("fips").set_index("fips")[["acs_name", "state_abbr"]]).reset_index()
    w["region"] = w["state_abbr"].map(STATE_TO_REGION)
    w["size_class"] = (w["population_1"] >= 250_000).map({True: "large (250k+)", False: "small (<250k)"})

    w["d_pti"] = w["price_to_income_2"] - w["price_to_income_1"]
    w["d_pay"] = w["payment_to_income_2"] - w["payment_to_income_1"]
    w["pct_price"] = 100 * (w["zhvi_2024usd_2"] / w["zhvi_2024usd_1"] - 1)
    w["pct_income"] = 100 * (w["median_hh_income_2024usd_2"] / w["median_hh_income_2024usd_1"] - 1)
    w["pct_pop"] = 100 * (w["population_2"] / w["population_1"] - 1)
    w["d_unemp"] = w["unemp_rate_2"] - w["unemp_rate_1"]
    w["d_renter"] = 100 * (w["renter_share_2"] - w["renter_share_1"])

    cf = annual_payment(w["zhvi_2024usd_2"], w["mortgage_rate_1"]) / w["median_hh_income_2024usd_2"]
    w["d_pay_from_price_income"] = cf - w["payment_to_income_1"]
    w["d_pay_from_rate"] = w["payment_to_income_2"] - cf
    w.to_csv(OUT / "county_changes.csv", index=False)

    top = w.nlargest(20, "d_pti")[["fips", "acs_name", "state_abbr", "region", "price_to_income_1",
                                     "price_to_income_2", "d_pti"]]
    top.to_csv(OUT / "top_counties.csv", index=False)
    by_state = (w.groupby("state_abbr").agg(counties=("fips", "size"), median_d_pti=("d_pti", "median"))
                .sort_values("median_d_pti", ascending=False).round(3))
    by_state.to_csv(OUT / "state_changes.csv")

    cols = ["d_pti", "d_unemp", "pct_income", "pct_pop", "d_renter"]
    z = w[cols + ["region"]].dropna()
    z[cols] = (z[cols] - z[cols].mean()) / z[cols].std()
    model = smf.ols("d_pti ~ d_unemp + pct_income + pct_pop + d_renter + C(region)", data=z).fit(cov_type="HC1")
    (OUT / "regression.txt").write_text(model.summary().as_text())

    summary = {
        "counties": len(w),
        "rq1": {
            "median_pti": {P1: round(w["price_to_income_1"].median(), 2), P2: round(w["price_to_income_2"].median(), 2)},
            "median_payment_to_income": {P1: round(w["payment_to_income_1"].median(), 3),
                                          P2: round(w["payment_to_income_2"].median(), 3)},
            "share_counties_pti_rose": round((w["d_pti"] > 0).mean(), 3),
            "median_pct_change_price": round(w["pct_price"].median(), 1),
            "median_pct_change_income": round(w["pct_income"].median(), 1),
        },
        "rq2": {
            "median_d_pti_by_region": w.groupby("region")["d_pti"].median().round(3).to_dict(),
            "median_d_pti_by_size": w.groupby("size_class")["d_pti"].median().round(3).to_dict(),
            "top5_states": by_state.head(5)["median_d_pti"].to_dict(),
        },
        "rq3": {"r_squared": round(model.rsquared, 3), "n": int(model.nobs),
                "std_coefficients": model.params.round(3).to_dict(),
                "p_values": model.pvalues.round(4).to_dict()},
        "rq4": {
            "median_d_payment_to_income": round(w["d_pay"].median(), 3),
            "median_part_from_price_income": round(w["d_pay_from_price_income"].median(), 3),
            "median_part_from_rate": round(w["d_pay_from_rate"].median(), 3),
            "mortgage_rate": {P1: round(w["mortgage_rate_1"].iloc[0], 2), P2: round(w["mortgage_rate_2"].iloc[0], 2)},
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
