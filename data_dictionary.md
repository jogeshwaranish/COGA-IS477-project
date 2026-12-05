# Data Dictionary

This file describes every column in the two analysis tables the pipeline produces. All dollar values are in 2024 dollars, converted with CPI-U (CPIAUCSL, 2024 annual average = 313.698). The two periods are the ACS 5-year windows 2015-2019 and 2020-2024.

## `data/processed/county_period.csv`

Built by [`scripts/10_integrate.py`](scripts/10_integrate.py). One row per county per period: 2,996 counties × 2 periods = 5,992 rows. The key is `fips` + `period`.

| column | type | units | source | description |
|---|---|---|---|---|
| `fips` | string | 5-digit code | ACS / Zillow / BLS | County FIPS code (2-digit state + 3-digit county), zero-padded. Join key. |
| `period` | string | none | derived | `"2015-2019"` or `"2020-2024"`. Join key. |
| `acs_name` | string | none | ACS | County name as published by the Census Bureau, e.g. "Autauga County, Alabama". |
| `state_abbr` | string | 2-letter code | Zillow | State postal abbreviation. |
| `population` | float | persons | ACS B01003_001E | Total population, 5-year estimate. |
| `median_hh_income_2024usd` | float | 2024 USD per year | ACS B19013_001E | Median household income, converted from the ACS vintage's dollars to 2024 dollars. |
| `income_cv` | float | ratio | derived from ACS B19013 | Coefficient of variation of median income: (margin of error / 1.645) / estimate. Higher means less reliable. |
| `income_low_reliability` | boolean | none | derived | `True` when `income_cv` is above 0.30. Flagged, not dropped. |
| `median_gross_rent_2024usd` | float | 2024 USD per month | ACS B25064_001E | Median gross rent, converted to 2024 dollars. |
| `acs_median_home_value_2024usd` | float | 2024 USD | ACS B25077_001E | Median owner-reported home value, converted to 2024 dollars. Used to cross-check Zillow. |
| `renter_share` | float | share (0 to 1) | derived from ACS B25003 | Renter-occupied units divided by all occupied units. |
| `zhvi_2024usd` | float | 2024 USD | Zillow ZHVI | Typical home value (all homes, middle tier, smoothed, seasonally adjusted). Each month is converted to 2024 dollars, then averaged over the period. |
| `zillow_months` | integer | months | Zillow ZHVI | Number of months with a Zillow value in the period (maximum 60). |
| `labor_force` | float | persons | BLS LAUS | Average annual labor force over the period's five years. |
| `unemp_rate` | float | percent | derived from BLS LAUS | Pooled unemployment rate for the period: total unemployed ÷ total labor force × 100. |
| `bls_years` | integer | years | BLS LAUS | Number of years of BLS data in the period (5 for every row). |
| `mortgage_rate` | float | percent | FRED MORTGAGE30US | Average 30-year fixed mortgage rate for the period (national; same for every county). 3.99 for 2015-2019, 4.98 for 2020-2024. |
| `price_to_income` | float | ratio | derived | `zhvi_2024usd` ÷ `median_hh_income_2024usd`. Main affordability measure; higher is less affordable. |
| `annual_payment_2024usd` | float | 2024 USD per year | derived | Yearly principal and interest on the typical home with 20% down and a 30-year fixed loan at `mortgage_rate`. |
| `payment_to_income` | float | share (0 to 1) | derived | `annual_payment_2024usd` ÷ `median_hh_income_2024usd`. Secondary affordability measure that reflects interest rates. |

## `results/analysis/county_changes.csv`

Built by [`scripts/12_analyze.py`](scripts/12_analyze.py). One row per county (2,996 rows), with both periods side by side. Columns ending in `_1` are 2015-2019 and columns ending in `_2` are 2020-2024. Changes are always 2020-2024 minus 2015-2019.

| column | type | units | source | description |
|---|---|---|---|---|
| `fips` | string | 5-digit code | county_period | County FIPS code. Key. |
| `population_1`, `population_2` | float | persons | county_period | `population` in each period. |
| `median_hh_income_2024usd_1`, `median_hh_income_2024usd_2` | float | 2024 USD per year | county_period | `median_hh_income_2024usd` in each period. |
| `zhvi_2024usd_1`, `zhvi_2024usd_2` | float | 2024 USD | county_period | `zhvi_2024usd` in each period. |
| `unemp_rate_1`, `unemp_rate_2` | float | percent | county_period | `unemp_rate` in each period. |
| `renter_share_1`, `renter_share_2` | float | share (0 to 1) | county_period | `renter_share` in each period. |
| `mortgage_rate_1`, `mortgage_rate_2` | float | percent | county_period | `mortgage_rate` in each period. |
| `price_to_income_1`, `price_to_income_2` | float | ratio | county_period | `price_to_income` in each period. |
| `payment_to_income_1`, `payment_to_income_2` | float | share (0 to 1) | county_period | `payment_to_income` in each period. |
| `acs_name` | string | none | county_period | County name. |
| `state_abbr` | string | 2-letter code | county_period | State postal abbreviation. |
| `region` | string | none | derived | Census Bureau region (Northeast, Midwest, South, West), mapped from `state_abbr`. |
| `size_class` | string | none | derived | `"large (250k+)"` if 2015-2019 population is at least 250,000, otherwise `"small (<250k)"`. |
| `d_pti` | float | ratio points | derived | Change in price-to-income. Positive means the county became less affordable. |
| `d_pay` | float | share points | derived | Change in payment-to-income. |
| `pct_price` | float | percent | derived | Percent change in `zhvi_2024usd`. |
| `pct_income` | float | percent | derived | Percent change in `median_hh_income_2024usd`. |
| `pct_pop` | float | percent | derived | Percent change in `population`. |
| `d_unemp` | float | percentage points | derived | Change in `unemp_rate`. |
| `d_renter` | float | percentage points | derived | Change in `renter_share`, times 100. |
| `d_pay_from_price_income` | float | share points | derived | Part of `d_pay` explained by prices and incomes: payment-to-income at 2020-2024 prices and incomes but the 2015-2019 mortgage rate, minus `payment_to_income_1`. |
| `d_pay_from_rate` | float | share points | derived | Part of `d_pay` explained by the change in mortgage rates: `payment_to_income_2` minus that same counterfactual. The two parts add up to `d_pay`. |