"""Shared plumbing for the 2026 outlook: paths, loaders, chart style, metric store."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CURATED = ROOT / "data" / "curated" / "curated_2026.csv"
CHARTS = ROOT / "output" / "charts"
TABLES = ROOT / "output" / "tables"
METRICS = ROOT / "output" / "metrics.json"
for p in (RAW, CHARTS, TABLES):
    p.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- palette
NAVY = "#0B2545"
INK = "#1d2433"
MUTED = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
YELLOW = "#f2a600"
MAGENTA = "#ee7fac"
GREEN = "#008a17"
VIOLET = "#6a4ce2"
RED = "#ec4647"
GREY = "#9ca3af"
SERIES = [BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED]


def _font():
    for name in ("Inter", "DejaVu Sans"):
        if any(name in f.name for f in font_manager.fontManager.ttflist):
            return name
    return "sans-serif"


plt.rcParams.update({
    "font.family": _font(),
    "font.size": 9.5,
    "axes.edgecolor": GREY,
    "axes.labelcolor": INK,
    "axes.titleweight": "semibold",
    "axes.titlesize": 11,
    "axes.titlelocation": "left",
    "axes.titlepad": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.frameon": False,
    "legend.fontsize": 8.5,
    "lines.linewidth": 2.0,
    "figure.dpi": 110,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
})


def fig(w=7.2, h=3.4):
    return plt.subplots(figsize=(w, h))


def save(f, name, source=None):
    """Save chart with a small source line, return relative path."""
    if source:
        f.text(0.0, -0.02, f"Source: {source}", fontsize=7.5, color=MUTED,
               ha="left", va="top", transform=f.transFigure)
    out = CHARTS / f"{name}.png"
    f.savefig(out, facecolor="white")
    plt.close(f)
    return out


def date_axis(ax, fmt="%b %y", interval=None):
    if interval:
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter(fmt))


def end_label(ax, x, y, text, color, dx=4, dy=0, size=8.5, weight="semibold"):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points",
                color=color, fontsize=size, fontweight=weight, va="center")


# ---------------------------------------------------------------- data
def raw(name: str, **kw) -> pd.DataFrame:
    path = RAW / name
    if not path.exists():
        raise FileNotFoundError(f"{path} missing. Run `python -m src.fetch` first.")
    return pd.read_csv(path, **kw)


def curated(series: str | None = None) -> pd.DataFrame:
    df = pd.read_csv(CURATED, parse_dates=["date"])
    if series:
        df = df[df.series == series].sort_values("date")
    return df


def cseries(series: str) -> pd.Series:
    d = curated(series)
    return pd.Series(d.value.values, index=d.date, name=series)


# ---------------------------------------------------------------- metrics
def metric(key: str, value):
    data = json.loads(METRICS.read_text()) if METRICS.exists() else {}
    if hasattr(value, "item"):
        value = value.item()
    data[key] = round(value, 4) if isinstance(value, float) else value
    METRICS.write_text(json.dumps(data, indent=2, sort_keys=True))


def table(df: pd.DataFrame, name: str):
    df.to_csv(TABLES / f"{name}.csv", index=True)
