# U.S. County Housing Affordability, 2015–2019 vs. 2020–2024

**Course:** IS 477 — Data Management, Curation & Reproducibility (Fall 2026)  
**Repository:** [COGA-IS477-project](https://github.com/jogeshwaranish/COGA-IS477-project)

## Contributors

* **Anish Bellamkonda** — Pipeline orchestration ([`run_all.py`](run_all.py)), dependency management ([`requirements.txt`](requirements.txt), [`requirements-lock.txt`](requirements-lock.txt)), licensing ([`LICENSE`](LICENSE), [`DATA_LICENSE.md`](DATA_LICENSE.md)), and data quality, cleaning, and future work documentation.
* **Aron Rista** — Visualization ([`scripts/13_visualize.py`](scripts/13_visualize.py)), schema and DataCite metadata ([`data_dictionary.md`](data_dictionary.md), [`metadata.json`](metadata.json)), and integration, storage, and challenges documentation.
* **Eman Siddiqi** — Repository data tracking ([`.gitignore`](.gitignore)), raw and processed data curation, dataset profiles, reproducibility instructions, and final release verification.
* **Steven Wang** — Post-integration population coverage validation ([`scripts/11_quality_post.py`](scripts/11_quality_post.py)), statistical and decomposition analysis ([`scripts/12_analyze.py`](scripts/12_analyze.py)), and executive summary, findings, and references documentation.

> **Contribution Statement:** All four team members contributed to project design, pipeline development, quality assurance, and final report authoring, with each member committing their assigned scripts, documentation, and review updates directly to the repository history.

## Summary

Housing affordability in the United States deteriorated sharply between the late-2010s and the post-2020 housing market, yet national headlines often obscure how unevenly those pressures landed across local communities and whether higher monthly mortgage burdens stemmed primarily from surging home prices or rising interest rates. This project investigates county-level changes in U.S. housing affordability between two five-year windows—**2015–2019** and **2020–2024**—by integrating four public data sources into a reproducible panel of **2,996 U.S. counties** ([`data/processed/county_period.csv`](data/processed/county_period.csv)).

Our workflow addresses four research questions:

1. **RQ1 (Overall Affordability Shift):** How did county-level price-to-income and mortgage payment-to-income ratios change between 2015–2019 and 2020–2024?
2. **RQ2 (Geographic and Size Patterns):** Which states, Census regions, and county population tiers experienced the largest declines in affordability?
3. **RQ3 (Local Economic Correlates):** Which local economic and demographic shifts—unemployment rate changes, real income growth, population growth, and renter-share changes—are associated with larger affordability losses?
4. **RQ4 (Price vs. Interest Rate Decomposition):** How much of the increase in monthly mortgage payment burden came from home price growth outpacing household income versus higher 30-year fixed mortgage rates?

Across the 2,996 counties tracked in both periods, housing became less affordable in **89.3%** of counties. The median price-to-income ratio rose from **2.85** in 2015–2019 to **3.32** in 2020–2024 as inflation-adjusted median home values climbed **22.0%** while real median household income grew only **3.4%**. Monthly payment-to-income burden rose from **13.0%** (`0.130`) to **17.1%** (`0.171`), with **56%** (`0.023` of the `0.041` median increase) driven by home prices outpacing incomes and the remainder (`0.019`) driven by average 30-year mortgage rates rising from **3.99%** to **4.98%**. Affordability losses were steepest in the West (median price-to-income increase of **+0.927**) and in large counties of 250,000 or more residents (**+0.652** vs. **+0.480** in smaller counties).

We structured the repository around the **USGS Science Data Lifecycle Model** (Plan, Acquire, Process, Analyze, Preserve, and Publish/Share):

* **Plan & Acquire:** Stages 01–04 ([`scripts/01_acquire_zillow.py`](scripts/01_acquire_zillow.py) through [`scripts/04_acquire_fred.py`](scripts/04_acquire_fred.py)) retrieve Zillow ZHVI, U.S. Census ACS 5-year estimates, BLS LAUS spreadsheets, and FRED macroeconomic series while recording SHA-256 checksums in raw `MANIFEST.json` files.
* **Process:** Stages 05–11 ([`scripts/05_profile_raw.py`](scripts/05_profile_raw.py) through [`scripts/11_quality_post.py`](scripts/11_quality_post.py)) profile raw inputs, standardize five-digit FIPS identifiers, adjust monetary values to 2024 dollars via CPI-U, join sources into [`data/processed/county_period.csv`](data/processed/county_period.csv), and validate pre- and post-integration quality metrics in [`results/quality/`](results/quality/).
* **Analyze:** Stages 12–13 ([`scripts/12_analyze.py`](scripts/12_analyze.py) and [`scripts/13_visualize.py`](scripts/13_visualize.py)) compute period deltas, standardized regressions, counterfactual payment decompositions, and publication figures in [`results/analysis/`](results/analysis/) and [`results/figures/`](results/figures/).
* **Preserve & Publish/Share:** Standardized schemas ([`data_dictionary.md`](data_dictionary.md)), DataCite metadata ([`metadata.json`](metadata.json)), explicit code and data licenses ([`LICENSE`](LICENSE), [`DATA_LICENSE.md`](DATA_LICENSE.md)), and deterministic execution via [`run_all.py`](run_all.py) ensure the workflow remains transparent and reproducible.

## Quick Start Instructions

### 1. Clone the Repository
Open your terminal, clone the repository, and navigate into the project directory:
```bash
git clone [https://github.com/jogeshwaranish/COGA-IS477-project.git](https://github.com/jogeshwaranish/COGA-IS477-project.git)
cd COGA-IS477-project
```

### 2. Install Dependencies
Install the required Python packages:
```bash
pip install -r requirements.txt
```

### 3. Set Your Census API Key
Set your U.S. Census API key as an environment variable using the command for your operating system and remember to activate it:

* **Windows (PowerShell):**
  ```powershell
  $env:CENSUS_API_KEY="your_api_key"
  ```
* **macOS / Linux:**
  ```bash
  export CENSUS_API_KEY="your_key_here"
  ```

### 4. Run the Pipeline
Execute the main script to run the data pipeline and analysis:
```bash
python run_all.py
```

# Data Profiles

This project uses four primary data sources: Zillow, the American Community Survey (ACS), the Bureau of Labor Statistics Local Area Unemployment Statistics (BLS LAUS), and the Federal Reserve Economic Data (FRED) database. Together, these datasets provide information about housing prices, household income, population, rental conditions, employment, unemployment, mortgage rates, and inflation.

The datasets are used to investigate changes in U.S. housing affordability between two periods: 2015–2019 and 2020–2024. Each source contributes a different perspective on affordability. Zillow provides housing market values, ACS provides demographic and household financial information, BLS provides county-level labor market conditions, and FRED supplies national economic indicators.

All county-level datasets are integrated using five-digit Federal Information Processing Standards (FIPS) county codes. Data is aggregated into comparable five-year periods to support analysis across counties and regions.

## 1. Zillow Home Value Index (ZHVI)

### Structure and Content

The Zillow Home Value Index (ZHVI) is a housing market dataset published by Zillow Research. This project uses the county-level ZHVI for all homes, including single-family residences and condominiums, using the middle-tier, smoothed, and seasonally adjusted measure.

The dataset provides estimates of typical home values for counties across the United States. It contains historical monthly observations beginning in 2000 and continuing through the latest available reporting period. Each record represents a geographic area, with monthly home value observations provided across separate columns.

The original dataset is distributed as a CSV file. Important fields include:

- `StateCodeFIPS`: Identifies the state using its FIPS code.
- `MunicipalCodeFIPS`: Identifies the county using its county FIPS code.
- `RegionName`: Provides the county or geographic area's name.
- `State`: Identifies the state associated with the observation.
- Monthly date columns: Contain estimated typical home values for each month.

The monthly observations are transformed during preprocessing to create comparable five-year averages for 2015–2019 and 2020–2024. State and county FIPS codes are combined into a standardized five-digit county identifier to support integration with ACS and BLS data.

**File information:**
- Format: CSV
- Original frequency: Monthly
- Geographic level: County
- Time coverage: 2000 through the latest available reporting period
- Records: [Insert number of county records after download]
- Repository location: `data/raw/zillow/`
- Source: https://www.zillow.com/research/data/

### Legal and Ethical Considerations

Zillow provides housing data for research and analytical purposes, but its Terms of Use restrict redistribution of its original datasets. Although the data is publicly accessible, this does not mean that the raw files can be freely republished or redistributed.

To respect these restrictions, the project maintains the Zillow download process and associated metadata rather than distributing the original raw CSV files through GitHub. The repository's `.gitignore` excludes files under `data/raw/zillow/` while allowing `MANIFEST.json` to remain.

Any analysis, visualizations, or findings derived from Zillow data should properly credit Zillow Research as the original source. The project should also avoid presenting Zillow estimates as exact transaction prices. ZHVI represents an estimated typical home value, not the actual sale price of every property in a county.

Another consideration is geographic coverage. Zillow may have less complete data for smaller or less populated counties. Missing observations should be documented rather than interpreted as evidence that housing markets in those counties did not change.

### Contribution to Research Questions

Zillow is the primary source for measuring changes in housing values across U.S. counties. It directly supports the project's first research question: How did housing affordability change between 2015–2019 and 2020–2024?

The project's main affordability measure compares typical home values with median household income from ACS. By examining changes in Zillow home values across both periods, the team can identify counties where housing prices increased substantially relative to local incomes.

Zillow also contributes to the second research question by helping identify geographic patterns in housing appreciation. Comparing county-level changes makes it possible to determine whether certain states or regions experienced larger declines in affordability.

Finally, Zillow home values support the project's fourth research question. By combining housing values with mortgage rates from FRED, the team can estimate how changes in home prices and borrowing costs affected the monthly cost of purchasing a home.

## 2. American Community Survey (ACS) 5-Year Estimates

### Structure and Content

The American Community Survey (ACS) is conducted by the U.S. Census Bureau and provides demographic, economic, social, and housing information about communities across the United States.

This project uses ACS five-year estimates for 2015–2019 and 2020–2024. Five-year estimates combine survey responses collected over a five-year period, providing more reliable estimates for smaller geographic areas, including counties.

The project retrieves data through the Census Bureau's API using the following tables:

- `B19013`: Median household income.
- `B01003`: Total population.
- `B25003`: Housing tenure, including owner-occupied and renter-occupied housing.
- `B25064`: Median gross rent.
- `B25077`: Median home value.

These variables provide information about household financial conditions, population changes, housing tenure, and rental costs.

The API returns structured JSON data, which is processed into tabular datasets for analysis. Each observation includes geographic identifiers, variable values, and associated geographic information. The county and state FIPS codes are used to construct the standardized five-digit county identifier.

The ACS data is transformed into a consistent structure so that the two five-year periods can be compared. Dollar-denominated variables are also adjusted to 2024 dollars where appropriate to account for inflation.

**File information:**
- Format: JSON from the Census API; processed tabular data (CSV).
- Frequency: Five-year estimates.
- Geographic level: County.
- Time coverage: 2015–2019 and 2020–2024.
- Tables: B19013, B01003, B25003, B25064, and B25077.
- Records: [Insert number of county observations after processing].
- Repository location: `data/raw/acs/` (confirm actual folder name).
- Source: https://api.census.gov/

### Legal and Ethical Considerations

ACS data is produced by the federal government and is generally considered public domain information. Researchers can access and analyze the data without purchasing a license.

However, the Census API requires responsible handling of API credentials. The project uses a Census API key stored as an environment variable named `CENSUS_API_KEY`. Team members should never commit their personal API keys to GitHub or include them directly in Python scripts.

The repository should keep API credentials in environment variables or an untracked `.env` file. The `.env` file should remain listed in `.gitignore` to prevent accidental disclosure.

There are also statistical and ethical considerations when interpreting ACS estimates. Because ACS results are survey-based estimates, they contain margins of error. Smaller counties may have less precise estimates due to smaller sample sizes.

Researchers should avoid treating estimates as exact population values. Large margins of error should be considered when comparing counties, particularly when differences between estimates are relatively small.

Additionally, five-year estimates represent overlapping survey periods rather than measurements taken at a single point in time. This distinction is important when interpreting changes between the two study periods.

### Contribution to Research Questions

ACS provides the household income and demographic information needed to evaluate housing affordability.

Its median household income variable (B19013) is especially important because it serves as the denominator in the project's price-to-income ratio. Comparing Zillow home values with ACS income allows the team to measure whether housing prices have increased faster than household earnings.

ACS also contributes to the third research question by providing population, renter share, and housing-related information that can help explain why some counties experienced greater affordability declines than others.

For example, counties experiencing substantial population growth may face increased housing demand. Similarly, counties with larger renter populations may have different housing market conditions than counties with higher homeownership rates.

The median gross rent variable also provides additional context about rental affordability, while median home value (B25077) provides an independent comparison against Zillow's home value estimates.

Overall, ACS allows the project to move beyond simply measuring home price increases and evaluate those increases relative to the economic conditions of households living in each county.

## 3. Bureau of Labor Statistics Local Area Unemployment Statistics (BLS LAUS)

### Structure and Content

The Local Area Unemployment Statistics (LAUS) program is maintained by the U.S. Bureau of Labor Statistics (BLS). It provides employment, unemployment, and labor force estimates for geographic areas throughout the United States.

This project uses county-level annual average LAUS data from 2015 through 2024. Unlike Zillow's monthly observations and ACS's five-year estimates, LAUS provides annual observations, making it useful for examining changes in local labor market conditions over time.

The dataset contains the following primary variables:

- State FIPS Code: Identifies the state.
- County FIPS Code: Identifies the county.
- Year: Identifies the reporting year.
- Labor force: Number of people employed or actively seeking employment.
- Employed: Number of people currently employed.
- Unemployed: Number of people unemployed and actively seeking work.
- Unemployment rate: Percentage of the labor force that is unemployed.

The project obtains annual county files named `laucntyYY.xlsx`, where `YY` represents the reporting year. These Excel files are processed using Python to extract relevant observations and standardize geographic identifiers.

The state and county FIPS codes are combined into a five-digit identifier. Annual values are then aggregated into the two comparison periods, 2015–2019 and 2020–2024.

**File information:**
- Format: Excel (`.xlsx`).
- Frequency: Annual averages.
- Geographic level: County.
- Time coverage: 2015–2024.
- Original files: `laucntyYY.xlsx`.
- Records: [Insert total records across the ten annual files].
- Repository location: `data/raw/bls_laus/` (confirm actual folder name).
- Source: https://www.bls.gov/lau/

### Legal and Ethical Considerations

BLS LAUS data is produced by a federal government agency and is generally available for public use without licensing fees or redistribution restrictions.

Although the dataset is publicly available, the project should properly identify the Bureau of Labor Statistics as the original source when presenting findings or visualizations.

One important consideration is that unemployment statistics do not capture every aspect of economic well-being. The unemployment rate only accounts for individuals who are unemployed and actively participating in the labor force. It does not fully represent underemployment, discouraged workers, differences in wages, or household financial stability.

Additionally, county-level labor market estimates may be revised as new information becomes available. The project should document the data retrieval date and maintain consistent reporting periods when comparing results.

### Contribution to Research Questions

BLS LAUS helps answer the project's third research question: What economic characteristics do counties with the largest declines in housing affordability have in common?

By incorporating county-level unemployment rates, employment, and labor force estimates, the team can investigate whether changes in local labor market conditions are associated with changes in housing affordability.

For example, counties with rising unemployment may experience weaker household financial stability, making increases in housing costs more difficult to manage. Conversely, counties with strong employment growth may experience increased housing demand and upward pressure on home values.

The dataset also supports comparisons across the two five-year periods. By calculating average annual unemployment rates for 2015–2019 and 2020–2024, the project can examine whether changes in employment conditions correspond with changes in price-to-income ratios.

BLS data therefore provides an important economic perspective that complements Zillow's housing market measurements and ACS's household income estimates.

## 4. Federal Reserve Economic Data (FRED)

### Structure and Content

Federal Reserve Economic Data (FRED) is an economic database maintained by the Federal Reserve Bank of St. Louis. It provides access to thousands of economic and financial time series from government agencies and other data providers.

Unlike Zillow, ACS, and BLS, which provide county-level information, this project uses national FRED indicators to account for broader economic conditions that influence housing affordability across the United States.

The project incorporates two primary FRED series:

**1. MORTGAGE30US: 30-Year Fixed Rate Mortgage Average**

This series measures the average interest rate for 30-year fixed-rate mortgages in the United States. It is published weekly and provides an indication of borrowing costs for prospective homeowners.

Mortgage rates are particularly important because they influence the monthly payments required to purchase a home. Even if home values remain constant, higher mortgage rates can increase the cost of financing a property.

**2. CPIAUCSL: Consumer Price Index for All Urban Consumers**

This series measures changes in the average price level of goods and services purchased by urban consumers. It is published monthly and is used as an indicator of inflation.

The project uses CPI to adjust dollar-denominated values into 2024 dollars. This allows household income and housing values from different periods to be compared in more consistent purchasing-power terms.

FRED data is available through its API and can be downloaded in CSV format. The downloaded time series contain dates and corresponding economic values.

The mortgage rate series contains weekly observations, while CPI contains monthly observations. Both series are aggregated into the two five-year comparison periods before being incorporated into the county-level analysis.

**File information:**
- Format: CSV.
- Mortgage rate frequency: Weekly.
- CPI frequency: Monthly.
- Geographic level: National.
- Time coverage: 2015–2024.
- Series: MORTGAGE30US and CPIAUCSL.
- Records: [Insert number of observations for each series].
- Repository location: `data/raw/fred/` (confirm actual folder name).
- Source: https://fred.stlouisfed.org/

### Legal and Ethical Considerations

FRED provides public access to economic time series, but users should recognize that FRED is a database and distribution platform. Individual series may originate from different agencies and have their own attribution and usage requirements.

The project should credit the Federal Reserve Bank of St. Louis and identify the original data sources associated with each series when appropriate.

If the project accesses data through an API, credentials should be stored in environment variables rather than committed to GitHub. API keys should not be included in publicly accessible scripts or configuration files.

There are also methodological considerations when interpreting national economic indicators. Mortgage rates and CPI are national measures and do not represent the exact economic conditions of individual counties.

Applying a national mortgage rate to every county provides a consistent comparison, but it does not account for differences in local lending markets, borrower creditworthiness, property taxes, insurance, or down payments.

Similarly, CPI is a general inflation measure and does not specifically measure changes in housing costs in every county.

These limitations should be acknowledged when interpreting the project's affordability estimates.

### Contribution to Research Questions

FRED contributes directly to the project's fourth research question: How much of the change in affordability came from home prices, and how much came from mortgage rates?

The 30-year mortgage rate series is used to estimate the monthly mortgage payments associated with purchasing a typical home in each county. By combining Zillow home values with mortgage rates, the team can estimate how borrowing costs affect housing affordability.

The project can compare the price-to-income ratio with the payment-to-income ratio to distinguish between changes in home prices and changes in financing costs.

For example, a county may experience moderate home value growth but still experience a substantial increase in monthly mortgage payments because interest rates have increased.

CPI also supports the project's overall methodology by allowing monetary values to be expressed in consistent 2024 dollars. This is particularly important when comparing median household income and home values across the two five-year periods.

Although FRED does not provide county-specific economic conditions, its national indicators help account for broader economic forces that influence housing affordability across the country.

## Summary of Dataset Integration

The four datasets work together to provide a comprehensive view of housing affordability.

| Dataset | Main contribution | Frequency | Geographic level |
|---|---|---|---|
| Zillow ZHVI | Typical home values | Monthly | County |
| ACS | Income, population, rent, housing tenure | Five-year estimates | County |
| BLS LAUS | Employment and unemployment | Annual | County |
| FRED | Mortgage rates and inflation | Weekly/monthly | National |

The integration process standardizes county identifiers using five-digit FIPS codes and aggregates Zillow and BLS observations into the two five-year periods. ACS already provides five-year estimates, while FRED indicators are averaged over the corresponding periods and applied across counties.

After integration, the datasets support the calculation of price-to-income and payment-to-income ratios. These measures allow the team to compare affordability changes across counties, identify regional patterns, and investigate how local economic conditions and national financial trends relate to housing affordability.

All transformations should be documented, and the original downloaded data should remain unchanged wherever redistribution restrictions permit. This approach helps ensure that the analysis is transparent, reproducible, and appropriately acknowledges the limitations of each source.

## Integration and Storage Strategy

### Storage

All data lives under [`data/`](data/) in three folders. [`data/raw/`](data/raw/) has each source exactly as we downloaded it: the ACS API responses as JSON, the ten BLS LAUS files as Excel (`laucnty15.xlsx` to `laucnty24.xlsx`), and the two FRED series as CSV. We never edit anything in there, and the file names match what the source calls them so they're easy to trace back. `data/interim/` has one cleaned CSV per source. Those get rebuilt on every run, so we don't commit them. [`data/processed/county_period.csv`](data/processed/county_period.csv) is the final table, and [`data_dictionary.md`](data_dictionary.md) explains each column.

Each raw folder has a `MANIFEST.json` with every file's SHA-256 checksum, source URL and download time. If a file changes when it's downloaded again, the script prints a warning. Zillow is the one exception to committing raw data. Its terms don't allow redistribution, so we only commit its [manifest](data/raw/zillow/MANIFEST.json) and the script pulls the CSV fresh each time. Since Zillow updates monthly, a rerun may give slightly different numbers than ours.

### Integration

[`10_integrate.py`](scripts/10_integrate.py) joins everything on the 5-digit county FIPS code plus the period (2015-2019 or 2020-2024).

The FIPS codes needed work first. Each source formats them a little differently, so the cleaning scripts zero-pad them to five digits, and `harmonize_fips()` in [`utils.py`](scripts/utils.py) fixes counties whose codes changed (Shannon County SD, Wade Hampton AK, and Bedford city VA). We left out Puerto Rico, Connecticut (it switched from counties to planning regions) and the old Valdez-Cordova area in Alaska, which split in 2019.

To line up the time periods, we averaged Zillow's monthly values and FRED's mortgage rates within each period and pooled the BLS years. ACS already comes in 5-year chunks. Every dollar amount is in 2024 dollars using CPI-U.

From [`integration_log.json`](results/quality/integration_log.json):

| Step | Result |
|---|---|
| ACS + Zillow | 6,074 matched; 191 ACS-only, 1 Zillow-only |
| + BLS | 6,074 matched; 190 BLS-only dropped |
| Counties in both periods | 82 rows dropped |
| Final table | 5,992 rows (2,996 counties x 2 periods) |

We only kept counties with data in both periods, since the whole point is measuring the change between them.

# Data Quality

We checked data quality two times. [`05_profile_raw.py`](scripts/05_profile_raw.py) profiled every file before any
cleaning ([pre_integration_report.md](results/quality/pre_integration_report.md)), and
[`11_quality_post.py`](scripts/11_quality_post.py) checked the final integrated table
([post_integration_report.md](results/quality/post_integration_report.md)). In the next few passages, we will discuss the following dimensions:
consistency, accuracy, timeliness and completeness. 

### Consistency

No data source had duplicate or bad FIPS codes. To further verify we checked each source's internal arithmetic. In the
ACS, renter plus owner households equals occupied units in every row. In BLS, employed plus unemployed
equals the labor force in every row, and every reported unemployment rate is within 0.15 points of
`unemployed / labor force`. The 78 BLS rates flagged as outside 0–100 are the 78 fully blank rows above.

The serious consistency problem was geographic. Connecticut replaced its 8 counties with 9 planning
regions, and the sources switched at different times. In 2015–2019 the ACS uses the old counties
(09001–09015) while BLS uses the new regions (09110–09190). In 2020–2024 Zillow still uses the old
counties while the ACS uses the regions. No single geography exists in all sources for both periods,
so we excluded Connecticut (see Data cleaning). After integration there are 0 duplicate
(fips, period) keys, 0 invalid FIPS, 0 negative values, every renter share is in [0, 1] and every
unemployment rate is in [0, 100].

### Accuracy

Because the data is already collected, we cannot find the truth. We checked accuracy by comparing ACS sources to Zillow sources. The ACS asks owners what their home is worth. Zillows ZHVI is a modeled market value. Each source measures the thing, but independently. Across counties, the correlation between ACS and Zillow data is r = 0.954 for 2015 to 2019 and r = 0.962 for 2020 to 2024. The median Zillow/ACS ratio is 1.065; Zillow values are six and a half percent higher, yet the two sources rank counties almost the same. For income, we calculated a coefficient of variation from each ACS margin of error, using CV = (MOE / 1.645) / estimate. Ten rows had CV greater than 0.30 during cleaning. Three of those rows remain in the final table. We kept those rows. Marked them in the income_low_reliability column, instead of dropping them. The median price-to-income ratio is 2.85 for 2015 to 2019 and 3.32 for 2020 to 2024. The seven county-periods with a price-to-income ratio above 15 are Pitkin and San Miguel (CO), Nantucket (MA), New York County (NY) and Teton (WY). These are resort and high‑cost places, not data errors, so we kept them.

### Timeliness
The 2020–2024 ACS 5-year release is the newest available data. The raw Zillow and FRED
files run to late 2026, but we cut every source to January 2015–December 2024 so the two periods match the
ACS vintages exactly. One issue does remain. The median county has 60 Zillow months in each period, but
461 county-period rows have fewer than 48, almost all in 2015–2019 (as few as 1 month, compared with at
least 57 in 2020–2024). For those counties the "2015–2019" price is really an average of the years that started popping up in and then continue.
We kept them and recorded the count in `zillow_months` column so that analyses can filter on it.

### Completeness
The raw Zillow file covers 3,107 counties. Within our 2015–2024 window (120 months), 17,928 monthly values
are missing (4.81%), concentrated in 622 counties that have at least one gap, mostly small counties where
Zillow's series starts late. The ACS has 3,220 county rows in the 2019 vintage and 3,222 in the 2024 vintage
with no blank cells, but 27 cells hold negative sentinel codes that mean "estimate not available": mostly
median gross rent (11) and median home value plus its margin of error (7 + 7), and one median household
income in 2024. BLS LAUS has 32,205 county-year rows, and 78 of them have all four numeric fields blank
(312 null cells). Both FRED series are complete for the window (521 weekly mortgage rates, 120 monthly CPI values).

Zillow limits coverage. 216 ACS counties have no Zillow series in 2015–2019 and 143 have none in 2020–2024,
which leaves 2,996 and 3,079 counties present in all three county-level sources. After integration the table
has 5,992 rows, exactly 2,996 counties × 2 periods, and every county appears in both periods. The only column
with nulls is `median_gross_rent_2024usd` (3 rows), which none of our affordability measures use. Because the
dropped counties are very small, the counties we kept cover 99.9% of the ACS population (excluding Puerto Rico
and Connecticut) in both periods.


### Why we believe the integration worked
- **The row counts add up.** 6,074 county-period rows matched across ACS, Zillow and BLS; removing the 82 rows
  for the 41 counties found in only one period leaves 5,992 rows, the final table size
  ([integration_log.json](results/quality/integration_log.json)).
- **Every lost row has a known cause:** Zillow's missing small counties, Puerto Rico, Connecticut
  and the Valdez-Cordova split.
- **The keys are clean:** no duplicate or invalid pairs, and every county has both periods.
- **Independent sources agree:** Zillow and ACS home values correlate at 0.95–0.96 after the join. A
  misaligned join on FIPS would destroy that correlation.


## Data cleaning

Each source has its own cleaning script, and each script writes the rows it changed or removed to a
`cleaning_log_*.json` file in [results/quality/](results/quality/). The steps are:

**FIPS harmonization (all county sources).** All three county sources go through one shared function,
`harmonize_fips` in [`utils.py`](scripts/utils.py), so they make the same geographic decisions. It drops
Puerto Rico (state 72), which has no Zillow or LAUS county series; Connecticut (state 09), because of the
county-to-planning-region switch described under Data quality; and the Valdez-Cordova, Alaska codes
(02261, 02063, 02066), because that census area split in 2019 with no one-to-one mapping. It also holds a
recode map for older county changes (Shannon County, SD → Oglala Lakota; Wade Hampton, AK → Kusilvak;
Bedford city, VA → Bedford County). The logs show 0 rows recoded, because the 2015+ vintages already use
the new codes, but we kept the map as a safeguard. Exclusions removed 960 Zillow rows (8 Connecticut counties
× 120 months), 176 ACS rows and 807 BLS rows.

**Zillow: wide to long** ([`06_clean_zillow.py`](scripts/06_clean_zillow.py)). Zillow publishes one row per
county with one column per month, which can't be joined on date. We melted the 3,107 county rows into one
row per (county, month) and kept January 2015–December 2024, giving 372,840 rows. We dropped the 17,928 rows
with no value (we didn't impute; a county simply contributes fewer months). There were 0 non-positive values
to remove. We moved Zillow's end-of-month dates to the first of the month so they line up with FRED's monthly
dates. Output: 353,952 rows covering 3,079 counties
([cleaning_log_zillow.json](results/quality/cleaning_log_zillow.json)).

**ACS: sentinel values to nulls** ([`07_clean_acs.py`](scripts/07_clean_acs.py)). The Census API returns large
negative numbers (such as −666666666) when an estimate isn't available. Left in, a single one would push a
county's average or ratio far off. We set all 27 of them to null. We mapped the 2019 vintage to the
2015–2019 period and 2024 to 2020–2024, then ran FIPS harmonization. We derived `renter_share` (renter ÷
occupied units) and an income CV from the margin of error, and flagged the 10 rows with CV > 0.30 without
dropping them. We dropped one row whose median household income was missing, because income is the
denominator of every affordability ratio. Output: 6,265 rows from 6,442
([cleaning_log_acs.json](results/quality/cleaning_log_acs.json)).

**BLS LAUS: missing counts and rate recomputation** ([`08_clean_bls.py`](scripts/08_clean_bls.py)). There were
no duplicate (fips, year) rows. We dropped the 78 rows with blank labor-force counts, since nothing in them
could be recovered. We then recomputed each unemployment rate as 100 × unemployed ÷ labor force, so the
rate always matches the counts we later aggregate. No row differed from the published rate by more than
0.15 points, so this only removes rounding. Output: 31,320 rows, with 3,132 counties having all ten years
([cleaning_log_bls.json](results/quality/cleaning_log_bls.json)).

**FRED: weekly mortgage rates to monthly** ([`09_clean_fred.py`](scripts/09_clean_fred.py)). MORTGAGE30US is
weekly, while CPI and Zillow are monthly. We averaged the weekly rates within each calendar month (no weeks
were missing), joined them to monthly CPI-U and kept the 2015–2024 window, producing all 120 expected months
([cleaning_log_fred.json](results/quality/cleaning_log_fred.json)).

**Inflation adjustment** ([`10_integrate.py`](scripts/10_integrate.py)). So the two periods compare in
real terms, every dollar value is converted to 2024 dollars using the 2024 average CPI-U (313.698). Monthly
ZHVI values are deflated before they're averaged into a period, and ACS dollar figures, which are published
in their vintage year's dollars, are scaled by the ratio of 2024 CPI to the vintage year's CPI.


## Findings

All quantitative outputs below are produced by [`scripts/12_analyze.py`](scripts/12_analyze.py) from [`data/processed/county_period.csv`](data/processed/county_period.csv) and saved in [`results/analysis/summary.json`](results/analysis/summary.json), [`results/analysis/county_changes.csv`](results/analysis/county_changes.csv), [`results/analysis/state_changes.csv`](results/analysis/state_changes.csv), [`results/analysis/top_counties.csv`](results/analysis/top_counties.csv), and [`results/analysis/regression.txt`](results/analysis/regression.txt).

![Two-period scatter plot of county price-to-income ratios](results/figures/fig1_pti_scatter.png)

### RQ1: Overall Affordability Shift
Across all **2,996** matched counties, housing became less affordable in **89.3%** of counties between 2015–2019 and 2020–2024, shown by points rising above the parity line in [`fig1_pti_scatter.png`](results/figures/fig1_pti_scatter.png). The median price-to-income ratio rose from **2.85** in 2015–2019 to **3.32** in 2020–2024 (+0.47). This increase reflects real home values (`zhvi_2024usd`) rising by a median of **22.0%**, while real median household income (`median_hh_income_2024usd`) grew by a median of **3.4%**. Over the same period, the median mortgage payment-to-income ratio rose from **0.130** (13.0%) to **0.171** (17.1%).

### RQ2: Regional, State, and County-Size Patterns
Price-to-income ratios increased across every Census region, led by the **West** with a median change of **+0.927**, ahead of the **South** (**+0.497**), **Northeast** (**+0.462**), and **Midwest** (**+0.425**). Counties with at least 250,000 residents in 2015–2019 saw a larger median price-to-income increase (**+0.652**) than counties under 250,000 residents (**+0.480**). Among individual states in [`results/analysis/state_changes.csv`](results/analysis/state_changes.csv) and [`fig2_state_change.png`](results/figures/fig2_state_change.png), the top five increases in median county price-to-income were **HI (+1.751)**, **ID (+1.601)**, **UT (+1.264)**, **WA (+1.142)**, and **ME (+1.067)**.

### RQ3: Economic Correlates of Affordability Losses
A standardized ordinary least squares regression with `HC1` robust standard errors and Census region fixed effects (`n = 2,996`, $R^2 = 0.360$; full table in [`results/analysis/regression.txt`](results/analysis/regression.txt)) links larger price-to-income gains to slower real income growth, faster population growth, and western geography:

| Standardized Predictor | Std. Coeff. | *p*-value | Direction |
|---|---:|---:|---|
| Real income growth (`pct_income`) | -0.397 | < 0.0001 | Higher income growth lowers price-to-income change |
| Population growth (`pct_pop`) | +0.322 | < 0.0001 | Higher population growth raises price-to-income change |
| West region vs. Midwest (`C(region)[T.West]`) | +1.111 | < 0.0001 | Larger increase in the West holding other variables fixed |
| Unemployment change (`d_unemp`) | +0.043 | 0.0554 | Small positive effect; slightly above the 0.05 threshold |
| Renter share change (`d_renter`) | -0.021 | 0.2440 | Statistically indistinguishable from zero |

### RQ4: Prices vs. Mortgage Rates
Comparing actual 2020–2024 payment-to-income against a counterfactual using 2020–2024 prices and incomes at the 2015–2019 average 30-year mortgage rate (**3.99%** vs. **4.98%** in 2020–2024; [`fig3_rq4_decomposition.png`](results/figures/fig3_rq4_decomposition.png)), the median payment-to-income increase of **+0.041** splits into **+0.023** from prices relative to incomes and **+0.019** from higher mortgage rates.

## Challenges

The first problem we hit was the Census API, which now requires a key. [`02_acquire_acs.py`](scripts/02_acquire_acs.py) reads it from a `CENSUS_API_KEY` environment variable so the key never ends up in the repo. ACS data is public domain, so we also committed the raw JSON in [`data/raw/acs/`](data/raw/acs/). If those files are already there the script skips the download, which means someone cloning the repo doesn't need a key.

Zillow was the opposite situation. We wanted all raw data in the repo, but Zillow's terms of use don't allow redistributing their files, so we only committed the download script and the [checksum manifest](data/raw/zillow/MANIFEST.json). The catch is that Zillow updates the file every month, and anyone rerunning the pipeline later could get slightly different numbers than ours. At least the script warns you when the checksum changes.

BLS rejected requests from our Python scripts until we added a descriptive User-Agent header in [`utils.py`](scripts/utils.py). Its spreadsheets were also messy, with title rows, a blank column and footnotes mixed in with the data, so the reader in [`loaders.py`](scripts/loaders.py) only keeps rows that have a numeric FIPS code and year.

ACS had its own quirk. Instead of leaving a missing value blank, the Census API fills in codes like -666666666, which would throw off any average they ended up in. [`07_clean_acs.py`](scripts/07_clean_acs.py) turns them into nulls first thing.

County codes changed more than we expected. Connecticut replaced its 8 counties with 9 planning regions, a few counties in South Dakota, Alaska and Virginia were renamed or merged, and Valdez-Cordova in Alaska split in two in 2019. To keep every cleaning script consistent, we put all of these rules in one function, `harmonize_fips()` in [`utils.py`](scripts/utils.py).

Some of our problems were our own fault. For most of the semester `.gitignore` excluded the entire `data/` folder, so the raw ACS, BLS and FRED files never got pushed, even though our status report said they had. We caught it while planning the final milestone and changed `.gitignore` to skip only the interim files and the raw Zillow CSV. Separately, the population coverage check in [`11_quality_post.py`](scripts/11_quality_post.py) printed 320.6, which turned out to be total population in millions rather than a share. It now divides by the ACS total.

Last, four people editing one README at the same time meant a lot of rejected pushes and diverged branches. Pulling before every edit, setting `git config pull.rebase true`, and having each person stick to their own sections cut down on most of it.

## Future work

### Lessons learned

**Check the units of computed values, not just whether the code runs.** The post-integration report
once listed "population share covered" as 320.6. That was total population in millions, not a share.
The script ran without errors, so nothing warned us. Every computed number needs a quick sanity
check against what it's supposed to mean.

**Make every step write a log.** Because each cleaning and integration step writes its counts to a
JSON log, we could account for every dropped row and write this report from real numbers. It also made
problems like Connecticut's geography change visible early.

**Pin down geography before anything else.** County FIPS codes look stable, but Connecticut's
planning regions, the Valdez-Cordova split and the uneven coverage across sources caused more work than
any single cleaning step.

### Possible extensions
- **Rural–urban classification.** We split counties into large and small at 250,000 people. Joining the
  USDA Rural-Urban Continuum Codes (also keyed on FIPS) would show whether affordability changed
  differently in metro, small-town and rural counties, which a single population cutoff can't capture.
- **Yearly instead of 5-year periods.** Two 5-year averages hide when affordability changed, in particular
  the jump in mortgage rates during 2022. Zillow, BLS and FRED are already annual or finer; ACS 1-year
  estimates (counties of 65,000+ people) would allow a yearly panel for larger counties.\
- **A fixed Zillow snapshot.** Because Zillow updates its file monthly, our numbers drift over time. Keeping
  a snapshot in access-controlled storage (such as Box) and depositing the release in Zenodo for a DOI would
  make the results exactly reproducible.




## References

### Datasets
* **Freddie Mac (via FRED):** *30-Year Fixed Rate Mortgage Average in the United States (`MORTGAGE30US`)*. Federal Reserve Bank of St. Louis. https://fred.stlouisfed.org/series/MORTGAGE30US ([`data/raw/fred/MORTGAGE30US.csv`](data/raw/fred/MORTGAGE30US.csv)).
* **U.S. Bureau of Economic Analysis / U.S. Bureau of Labor Statistics (via FRED):** *Consumer Price Index for All Urban Consumers: All Items in U.S. City Average (`CPIAUCSL`)*. Federal Reserve Bank of St. Louis. https://fred.stlouisfed.org/series/CPIAUCSL ([`data/raw/fred/CPIAUCSL.csv`](data/raw/fred/CPIAUCSL.csv)).
* **U.S. Bureau of Labor Statistics (BLS):** *Local Area Unemployment Statistics (LAUS) County Annual Averages, 2015–2024 (`laucnty15.xlsx`–`laucnty24.xlsx`)*. https://www.bls.gov/lau/ ([`data/raw/bls/`](data/raw/bls/)).
* **U.S. Census Bureau:** *American Community Survey (ACS) 5-Year Estimates, 2015–2019 and 2020–2024 (Tables `B01003`, `B19013`, `B25003`, `B25064`, `B25077`)*. https://api.census.gov/ ([`data/raw/acs/acs5_2019.json`](data/raw/acs/acs5_2019.json), [`data/raw/acs/acs5_2024.json`](data/raw/acs/acs5_2024.json)).
* **Zillow Research:** *Zillow Home Value Index (ZHVI) — All Homes (SFR, Condo/Co-op) Time Series, Smoothed, Seasonally Adjusted, Middle Tier, County Level*. https://www.zillow.com/research/data/ ([`data/raw/zillow/MANIFEST.json`](data/raw/zillow/MANIFEST.json)).

### Software Packages
* **matplotlib:** Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95. https://matplotlib.org/
* **openpyxl:** Gazoni, E., & Clark, C. *openpyxl — A Python library to read/write Excel 2010 xlsx/xlsm files*. https://openpyxl.readthedocs.io/
* **pandas:** McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61. https://pandas.pydata.org/
* **requests:** Reitz, K., et al. *Requests: HTTP for Humans*. https://requests.readthedocs.io/
* **statsmodels:** Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96. https://www.statsmodels.org/