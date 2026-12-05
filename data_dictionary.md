# Data Dictionary

Columns for the two main output tables. A few notes that apply to everything:

- All dollar amounts are in 2024 dollars (adjusted with CPI-U from FRED).
- The two periods are the ACS 5-year windows: 2015-2019 and 2020-2024.

## data/processed/county_period.csv

Made by [10_integrate.py](scripts/10_integrate.py). One row per county per period, so 2,996 counties x 2 periods = 5,992 rows. Key is fips + period.

| column | type | units | source | description |
|---|---|---|---|---|
| fips | string | 5-digit code | ACS/Zillow/BLS | County FIPS code, used to join everything |
| period | string | - | derived | "2015-2019" or "2020-2024" |
| acs_name | string | - | ACS | County name, e.g. "Autauga County, Alabama" |
| state_abbr | string | - | Zillow | State abbreviation |
| population | float | people | ACS (B01003) | Total population |
| median_hh_income_2024usd | float | $/year | ACS (B19013) | Median household income |
| income_cv | float | ratio | derived | How noisy the income estimate is: (MOE / 1.645) / estimate |
| income_low_reliability | bool | - | derived | True if income_cv > 0.30. We flag these, we don't drop them |
| median_gross_rent_2024usd | float | $/month | ACS (B25064) | Median gross rent |
| acs_median_home_value_2024usd | float | $ | ACS (B25077) | Median home value reported by owners. We use it to sanity check Zillow |
| renter_share | float | 0 to 1 | derived from ACS (B25003) | Renter households / all occupied households |
| zhvi_2024usd | float | $ | Zillow | Typical home value, averaged over the period's months |
| zillow_months | int | months | Zillow | How many months had a Zillow value (max 60) |
| labor_force | float | people | BLS | Average yearly labor force |
| unemp_rate | float | % | derived from BLS | Total unemployed / total labor force over the 5 years |
| bls_years | int | years | BLS | Years of BLS data in the period (always 5) |
| mortgage_rate | float | % | FRED | Average 30-year fixed rate for the period. Same for every county (3.99 then 4.98) |
| price_to_income | float | ratio | derived | zhvi / median income. Higher = less affordable |
| annual_payment_2024usd | float | $/year | derived | Yearly mortgage payment on the typical home, 20% down, 30-year fixed |
| payment_to_income | float | 0 to 1 | derived | annual payment / median income |

## results/analysis/county_changes.csv

Made by [12_analyze.py](scripts/12_analyze.py). One row per county (2,996 rows) with both periods next to each other. `_1` means 2015-2019 and `_2` means 2020-2024. Every change is the later period minus the earlier one.

| column | type | units | source | description |
|---|---|---|---|---|
| fips | string | 5-digit code | county_period | County FIPS code |
| population_1, population_2 | float | people | county_period | Population each period |
| median_hh_income_2024usd_1, _2 | float | $/year | county_period | Median income each period |
| zhvi_2024usd_1, _2 | float | $ | county_period | Zillow home value each period |
| unemp_rate_1, _2 | float | % | county_period | Unemployment rate each period |
| renter_share_1, _2 | float | 0 to 1 | county_period | Renter share each period |
| mortgage_rate_1, _2 | float | % | county_period | Mortgage rate each period |
| price_to_income_1, _2 | float | ratio | county_period | Price-to-income each period |
| payment_to_income_1, _2 | float | 0 to 1 | county_period | Payment-to-income each period |
| acs_name | string | - | county_period | County name |
| state_abbr | string | - | county_period | State abbreviation |
| region | string | - | derived | Census region (Northeast, Midwest, South, West) |
| size_class | string | - | derived | "large (250k+)" or "small (<250k)", based on 2015-2019 population |
| d_pti | float | ratio | derived | Change in price-to-income. Positive = got less affordable |
| d_pay | float | 0 to 1 | derived | Change in payment-to-income |
| pct_price | float | % | derived | % change in home value |
| pct_income | float | % | derived | % change in median income |
| pct_pop | float | % | derived | % change in population |
| d_unemp | float | pct points | derived | Change in unemployment rate |
| d_renter | float | pct points | derived | Change in renter share (x100) |
| d_pay_from_price_income | float | 0 to 1 | derived | Part of d_pay that comes from prices and incomes (holds the mortgage rate at the 2015-2019 level) |
| d_pay_from_rate | float | 0 to 1 | derived | Part of d_pay that comes from the mortgage rate change. This plus the one above = d_pay |