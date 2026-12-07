# Data Licenses

Our code is MIT-licensed (see [LICENSE](LICENSE)). The data keeps its original terms:

| Dataset | Source | License / terms | In this repo? |
|---|---|---|---|
| ACS 5-year | U.S. Census Bureau | Public domain | Yes, `data/raw/acs/` |
| LAUS | U.S. Bureau of Labor Statistics | Public domain | Yes, `data/raw/bls/` |
| CPIAUCSL | BLS, via FRED | Public domain | Yes, `data/raw/fred/` |
| MORTGAGE30US | Freddie Mac, via FRED | © Freddie Mac, reprinted with permission; cite source | Yes, `data/raw/fred/` |
| ZHVI | Zillow Research | Free to use with attribution, under Zillow's Terms of Use | No, stored on [Box](https://uofi.box.com/s/y8rzr7og0y6m38mzmghbuncdxkuenkez); downloaded by `scripts/01_acquire_zillow.py` |

The Box copy is the exact Zillow file we used; its SHA-256 is in `data/raw/zillow/MANIFEST.json`.

Full citations for every dataset are in the README's References section.