# Data Licenses

Our code is MIT-licensed (see [LICENSE](LICENSE)). The data keeps its original terms:

| Dataset | Source | License / terms | In this repo? |
|---|---|---|---|
| ACS 5-year | U.S. Census Bureau | Public domain | Yes, `data/raw/acs/` |
| LAUS | U.S. Bureau of Labor Statistics | Public domain | Yes, `data/raw/bls/` |
| CPIAUCSL | BLS, via FRED | Public domain | Yes, `data/raw/fred/` |
| MORTGAGE30US | Freddie Mac, via FRED | © Freddie Mac, reprinted with permission; cite source | Yes, `data/raw/fred/` |
| ZHVI | Zillow Research | Free to use with attribution, under Zillow's Terms of Use | No, downloaded by `scripts/01_acquire_zillow.py` |

Zillow updates its file monthly, so your numbers may differ slightly from ours. `data/raw/zillow/MANIFEST.json` stores the checksum of the file we used.

Full citations for every dataset are in the README's References section.