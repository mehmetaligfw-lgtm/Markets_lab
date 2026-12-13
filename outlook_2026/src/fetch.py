"""Pull the raw data.

Two layers:
1. Open datasets mirrored on GitHub (github.com/datasets). These are updated by
   their maintainers from FRED, EIA, the Fed H.10 release, Shiller and the World
   Bank, and they work from almost anywhere, including locked-down sandboxes.
2. Optional live pulls (Yahoo Finance, FRED, TCMB EVDS) for when you run this
   on your own machine. They fail quietly if the host or key is missing.

Usage:  python -m src.fetch            # GitHub layer only
        python -m src.fetch --live     # also try the live sources
"""
from __future__ import annotations

import os
import sys
import urllib.request

from .common import RAW

GH = "https://raw.githubusercontent.com/datasets"
DATASETS = {
    "spx_shiller_monthly.csv": f"{GH}/s-and-p-500/main/data/data.csv",
    "gold_monthly.csv": f"{GH}/gold-prices/main/data/monthly.csv",
    "brent_daily.csv": f"{GH}/oil-prices/main/data/brent-daily.csv",
    "wti_daily.csv": f"{GH}/oil-prices/main/data/wti-daily.csv",
    "natgas_daily.csv": f"{GH}/natural-gas/main/data/daily.csv",
    "vix_daily.csv": f"{GH}/finance-vix/main/data/vix-daily.csv",
    "us10y_monthly.csv": f"{GH}/bond-yields-us-10y/main/data/monthly.csv",
    "us_cpi_monthly.csv": f"{GH}/cpi-us/main/data/cpiai.csv",
    "fx_daily.csv": f"{GH}/exchange-rates/main/data/daily.csv",
    "wb_inflation.csv": f"{GH}/inflation/main/data/inflation-consumer.csv",
    "wb_gdp.csv": f"{GH}/gdp/main/data/gdp.csv",
}


def pull_github():
    for name, url in DATASETS.items():
        dest = RAW / name
        try:
            urllib.request.urlretrieve(url, dest)
            print(f"ok   {name}")
        except Exception as exc:  # noqa: BLE001
            print(f"fail {name}: {exc}")


def pull_live():
    """Optional. Needs: pip install yfinance; FRED and EVDS keys in env."""
    try:
        import yfinance as yf
        tickers = {"^GSPC": "spx", "^NDX": "ndx", "GC=F": "gold", "BZ=F": "brent",
                   "DX-Y.NYB": "dxy", "XU100.IS": "bist100", "TRY=X": "usdtry",
                   "BTC-USD": "btc", "EEM": "eem", "^N225": "nikkei"}
        px = yf.download(list(tickers), start="2024-01-01", auto_adjust=True,
                         progress=False)["Close"].rename(columns=tickers)
        px.to_csv(RAW / "live_yahoo_daily.csv")
        print("ok   live_yahoo_daily.csv")
    except Exception as exc:  # noqa: BLE001
        print(f"skip yahoo: {exc}")

    try:
        import pandas as pd
        ids = ["DGS2", "DGS10", "DFII10", "T10YIE", "DFEDTARU", "BAMLH0A0HYM2"]
        frames = [pd.read_csv(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={i}",
                              index_col=0, parse_dates=True) for i in ids]
        pd.concat(frames, axis=1).to_csv(RAW / "live_fred_daily.csv")
        print("ok   live_fred_daily.csv")
    except Exception as exc:  # noqa: BLE001
        print(f"skip fred: {exc}")

    key = os.environ.get("EVDS_API_KEY")
    if key:
        try:
            import pandas as pd
            series = "TP.FG.J0-TP.DK.USD.S.YTL-TP.AB.TOPLAM"
            url = (f"https://evds2.tcmb.gov.tr/service/evds/series={series}"
                   f"&startDate=01-01-2024&endDate=31-12-2026&type=csv")
            req = urllib.request.Request(url, headers={"key": key})
            with urllib.request.urlopen(req) as r:
                (RAW / "live_evds.csv").write_bytes(r.read())
            print("ok   live_evds.csv")
        except Exception as exc:  # noqa: BLE001
            print(f"skip evds: {exc}")
    else:
        print("skip evds: set EVDS_API_KEY to pull TCMB series directly")


if __name__ == "__main__":
    pull_github()
    if "--live" in sys.argv:
        pull_live()
