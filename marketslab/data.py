"""Loading the market data snapshot, plus optional helpers to refresh it.

The repo ships a CSV snapshot in data/raw so every chart can be rebuilt offline.
`refresh_*` functions pull fresh data if you have internet and the packages installed.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

FRED_NAMES = {
    "DGS2": "ust2y",
    "DEXUSEU": "eurusd_fred",
    "DCOILBRENTEU": "brent",
    "DJFUELUSGULF": "jet_fuel",
}


def load_market_data(start="2023-12-01"):
    """One daily DataFrame with every series. Columns are lower case names.

    Yields are in percent (4.74 means 4.74%), jet fuel is USD per gallon, Brent USD per barrel.
    Gaps from holidays are forward filled up to 3 days.
    """
    y = pd.read_csv(RAW / "yahoo_daily.csv", parse_dates=["date"])
    y = y.pivot_table(index="date", columns="symbol", values="close")
    f = pd.read_csv(RAW / "fred_daily.csv", parse_dates=["observation_date"])
    f = f.set_index("observation_date").rename(columns=FRED_NAMES)
    df = y.join(f, how="outer").sort_index()
    df = df[df.index >= start]
    return df.ffill(limit=3)


def load_policy_rates():
    """Step series of policy rates (TCMB one week repo, Fed funds upper bound), in decimals."""
    p = pd.read_csv(ROOT / "data" / "policy_rates.csv", parse_dates=["date"])
    return p.pivot_table(index="date", columns="bank", values="rate") / 100


def daily_policy_rates(index):
    """Policy rates forward filled onto a daily index."""
    p = load_policy_rates()
    full = p.reindex(p.index.union(index)).ffill()
    return full.reindex(index)


def refresh_yahoo(symbols, period="3y"):  # pragma: no cover - needs internet
    import yfinance as yf

    frames = []
    for ticker, name in symbols.items():
        s = yf.download(ticker, period=period, progress=False)["Close"].squeeze()
        frames.append(s.rename(name))
    return pd.concat(frames, axis=1)


def refresh_fred(series_ids, start="2023-12-01"):  # pragma: no cover - needs internet
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + ",".join(series_ids)
    df = pd.read_csv(url, parse_dates=["observation_date"]).set_index("observation_date")
    return df[df.index >= start]
