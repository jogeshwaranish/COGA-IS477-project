"""Stage 1a: download Zillow county ZHVI (all homes, mid-tier, smoothed, seasonally adjusted)."""
from loaders import ZILLOW_FILE
from utils import download, ensure_dirs



URL = "https://uofi.box.com/shared/static/y8rzr7og0y6m38mzmghbuncdxkuenkez.csv"

if __name__ == "__main__":
    ensure_dirs()
    # Raw Zillow file is git-ignored (Zillow Terms of Use: no redistribution); only MANIFEST.json is committed.
    download(URL, ZILLOW_FILE)