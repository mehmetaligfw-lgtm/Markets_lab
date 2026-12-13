"""Geopolitics through prices: the Hormuz oil shock, volatility and how
2026 compares with past supply shocks."""
import numpy as np
import pandas as pd

from ..common import (BLUE, GREY, MUTED, NAVY, ORANGE, RED, VIOLET, YELLOW,
                      date_axis, end_label, fig, metric, raw, save, table)
from .a1_macro import brent_daily

EVENTS = [
    ("2026-02-28", "US/Israel strike Iran"),
    ("2026-03-31", "Brent fut. $118"),
    ("2026-06-15", "deal hopes"),
    ("2026-09-16", "Fed hikes"),
    ("2026-11-20", "AI sell-off"),
]


def run():
    b = brent_daily()
    s = b.loc["2025-11-01":]
    f, ax = fig()
    ax.plot(s.index, s.values, color=NAVY, lw=1.4)
    ymax = s.max()
    for d, lab in EVENTS:
        ax.axvline(pd.Timestamp(d), color=RED if "Iran" in lab else GREY, lw=0.9)
        ax.text(pd.Timestamp(d), s.min() + 1, lab, rotation=90, fontsize=7.5, color=MUTED,
                va="bottom", ha="right")
    end_label(ax, s.index[-1], s.iloc[-1], f"${s.iloc[-1]:.0f}", NAVY)
    ax.set_ylabel("USD per barrel")
    ax.set_title("Brent spot: the largest supply disruption on record")
    date_axis(ax, "%b %y", 2)
    save(f, "g_brent_2026", "EIA Europe Brent spot via github.com/datasets/oil-prices; physical spot traded well above futures for most of the war")
    metric("brent_spot_2026_max", float(b.loc["2026"].max()))
    metric("brent_spot_2026_max_date", str(b.loc["2026"].idxmax().date()))
    metric("brent_spot_last", float(b.iloc[-1]))
    metric("brent_spot_last_date", str(b.index[-1].date()))
    metric("brent_spot_end2025", float(b.loc[:"2025-12-31"].iloc[-1]))

    # -------------------------------------------- shock comparison
    shocks = {"Iraq invades Kuwait (Aug 1990)": "1990-08-02",
              "Russia invades Ukraine (Feb 2022)": "2022-02-24",
              "Iran war / Hormuz (Feb 2026)": "2026-02-27"}
    rows = []
    f, ax = fig()
    for (lab, d0), c in zip(shocks.items(), [GREY, BLUE, ORANGE]):
        base = b.loc[:d0].iloc[-1]
        w = b.loc[d0:].iloc[:200]
        rel = (w / base - 1) * 100
        days = np.arange(len(rel))
        ax.plot(days, rel.values, color=c, lw=2.2 if "2026" in lab else 1.5, label=lab)
        rows.append([lab, base, w.max(), (w.max() / base - 1) * 100, int(np.argmax(w.values)),
                     (w.iloc[-1] / base - 1) * 100])
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("Trading days after the shock")
    ax.set_ylabel("% vs pre-shock price")
    ax.legend(loc="upper right")
    ax.set_title("Three oil shocks, same opening move, different endings")
    save(f, "g_oil_shocks", "EIA Brent spot via github.com/datasets/oil-prices; Markets Lab")
    t = pd.DataFrame(rows, columns=["shock", "pre_price", "peak", "peak_gain_pct", "days_to_peak", "gain_after_200d_pct"]).set_index("shock")
    table(t.round(1), "oil_shocks")
    metric("shock2026_peak_gain", float(t.iloc[2].peak_gain_pct))
    metric("shock2022_peak_gain", float(t.iloc[1].peak_gain_pct))
    metric("shock1990_peak_gain", float(t.iloc[0].peak_gain_pct))

    # -------------------------------------------- VIX
    v = raw("vix_daily.csv", parse_dates=["DATE"]).set_index("DATE")["CLOSE"]
    v26 = v.loc["2025-12-01":]
    f, ax = fig(7.2, 3.4)
    ax.plot(v26.index, v26.values, color=VIOLET, lw=1.3)
    ax.axhline(20, color=GREY, ls="--", lw=1)
    ax.axhline(v.loc["1990":].median(), color=GREY, ls=":", lw=1)
    ax.text(v26.index[3], 37.5, f"dotted: long-run median {v.loc['1990':].median():.0f}", fontsize=8, color=MUTED)
    top = v26.idxmax()
    ax.annotate(f"{v26.max():.1f}", (top, v26.max()), xytext=(4, 0), textcoords="offset points", color=VIOLET, fontsize=8.5)
    ax.set_ylim(10, 40)
    ax.set_title("VIX: calm on average, violent in bursts")
    date_axis(ax, "%b %y", 2)
    save(f, "g_vix", "Cboe VIX via github.com/datasets/finance-vix")
    metric("vix_days_above20_pct_2026", float((v.loc["2026"] > 20).mean() * 100))
    metric("vix_max_2026", float(v.loc["2026"].max()))
    metric("vix_max_2026_date", str(v.loc["2026"].idxmax().date()))
    metric("vix_last", float(v.iloc[-1]))
    metric("vix_median_2026", float(v.loc["2026"].median()))
    metric("vix_median_2025", float(v.loc["2025"].median()))

    # -------------------------------------------- natural gas (US, Henry Hub)
    ng = raw("natgas_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"]
    metric("henryhub_2026_avg", float(ng.loc["2026"].mean()))
    metric("henryhub_2025_avg", float(ng.loc["2025"].mean()))
