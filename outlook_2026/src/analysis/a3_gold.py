"""Gold and de-dollarisation: real price, real-rate link, bubble anatomy,
central bank demand, reserve currency shares."""
import numpy as np
import pandas as pd

from ..common import (AQUA, BLUE, GREY, MUTED, NAVY, ORANGE, RED, VIOLET, YELLOW,
                      cseries, curated, date_axis, end_label, fig, metric, raw,
                      save, table)
from .a1_macro import us10y


def gold_m() -> pd.Series:
    g = raw("gold_monthly.csv")
    g["Date"] = pd.to_datetime(g["Date"])
    return g.set_index("Date")["Price"]


def cpi_index() -> pd.Series:
    c = raw("us_cpi_monthly.csv", parse_dates=["Date"]).set_index("Date")["Index"]
    return c.asfreq("MS").interpolate()


def run():
    g = gold_m()
    cpi = cpi_index()
    real = (g * cpi.iloc[-1] / cpi.reindex(g.index)).dropna()
    metric("gold_real_peak_1980", float(real.loc["1979":"1981"].max()))
    metric("gold_real_peak_2026", float(real.loc["2025":].max()))
    metric("gold_real_peak_2026_date", str(real.loc["2025":].idxmax().date()))
    metric("gold_nominal_last_m", float(g.iloc[-1]))
    first = real[(real > real.loc["1979":"1981"].max()) & (real.index > "1990")].index[0]
    metric("gold_real_beats_1980_first", str(first.date()))

    f, ax = fig()
    s = real.loc["1970":]
    ax.plot(s.index, s.values, color=YELLOW, lw=1.6, label="Gold, in Nov 2026 dollars")
    ax.plot(g.loc["1970":].index, g.loc["1970":].values, color=NAVY, lw=1.1, label="Gold, nominal")
    ax.set_yscale("log")
    ax.set_yticks([300, 1000, 3000, 6000])
    ax.get_yaxis().set_major_formatter(lambda v, _: f"${v:,.0f}")
    ax.legend(loc="upper left")
    ax.set_title("Even after the crash, real gold sits far above the 1980 top")
    date_axis(ax, "%Y")
    save(f, "g_gold_real", "LBMA monthly averages via github.com/datasets/gold-prices; deflated by US CPI-U; Markets Lab")

    # --------------------------------------------- bubble anatomy: aligned at peak
    def path(peak, months=36):
        p = g.loc[peak:]
        return (p / p.iloc[0] * 100).iloc[: months + 1].reset_index(drop=True)
    paths = {"1980 peak": path("1980-01"), "2011 peak": path("2011-08"),
             "2026 peak": path(g.loc["2025":].idxmax().strftime("%Y-%m"))}
    f, ax = fig()
    for (lab, s), c in zip(paths.items(), [GREY, BLUE, ORANGE]):
        ax.plot(s.index, s.values, color=c, lw=2.4 if "2026" in lab else 1.6, label=lab)
        end_label(ax, s.index[-1], s.iloc[-1], f"{s.iloc[-1]:.0f}", c)
    ax.axhline(100, color=MUTED, lw=0.8)
    ax.set_xlabel("Months after the monthly-average peak")
    ax.set_ylabel("Peak = 100")
    ax.legend(loc="lower left")
    ax.set_title("Nine months in, the deepest of the three great gold unwinds")
    save(f, "g_gold_peaks", "LBMA monthly averages via github.com/datasets/gold-prices; Markets Lab")
    p26 = paths["2026 peak"]
    metric("gold_m_after_peak", int(p26.index[-1]))
    metric("gold_dd_from_peak_m", float(p26.iloc[-1] - 100))
    metric("gold_1980_same_m", float(paths["1980 peak"].iloc[p26.index[-1]] - 100))
    metric("gold_2011_same_m", float(paths["2011 peak"].iloc[p26.index[-1]] - 100))

    # --------------------------------------------- gold vs real yields, rolling beta
    cpi_y = (cpi / cpi.shift(12) - 1) * 100
    r10 = us10y() - cpi_y.rolling(12).mean()
    df = pd.concat({"lg": np.log(g), "r": r10}, axis=1).dropna().loc["2003":]
    dg = df.lg.diff(12) * 100
    dr = df.r.diff(12)
    roll = pd.concat({"dg": dg, "dr": dr}, axis=1).dropna()
    beta = roll.dg.rolling(60).cov(roll.dr) / roll.dr.rolling(60).var()
    metric("gold_beta_now", float(beta.iloc[-1]))
    metric("gold_beta_2003_2021", float(beta.loc["2008":"2021"].mean()))
    f, ax = fig()
    ax.plot(beta.index, beta.values, color=VIOLET)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.axvspan(pd.Timestamp("2022-03-01"), pd.Timestamp("2025-12-31"), color=YELLOW, alpha=0.12)
    ax.text(pd.Timestamp("2022-05-01"), -9, "the central-bank\nbuying era", fontsize=8, color=MUTED, va="top")
    end_label(ax, beta.index[-1], beta.iloc[-1], f"{beta.iloc[-1]:.1f}", VIOLET)
    ax.set_title("Gold's sensitivity to real yields (rolling 5y beta)")
    ax.set_ylabel("% gold move per +1pp real yield")
    date_axis(ax, "%Y")
    save(f, "g_gold_beta", "LBMA gold, US 10y and CPI via github.com/datasets; real yield = 10y minus trailing 12m CPI; Markets Lab")

    # --------------------------------------------- central bank buying
    f, ax = fig(7.2, 3.0)
    cats = ["Q3 2025", "Q3 2026", "Jan-Sep 2026", "FY 2025"]
    vals = [226.3, 321.2, 675, 848]
    cols = [GREY, YELLOW, YELLOW, GREY]
    bars = ax.barh(cats[::-1], vals[::-1], color=cols[::-1], height=0.55)
    for b_, v in zip(bars, vals[::-1]):
        ax.text(v + 10, b_.get_y() + b_.get_height() / 2, f"{v:,.0f}t", va="center", fontsize=9, color=NAVY)
    ax.set_xlim(0, 980)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    ax.set_title("Central banks bought more gold as the price fell")
    save(f, "g_cb_gold", "World Gold Council, Gold Demand Trends Q3 2026 (incl. WGC estimate of unreported buying)")

    # --------------------------------------------- COFER shares
    c = curated()
    sh = c[c.series.isin(["cofer_usd", "cofer_eur", "cofer_cny"])].pivot(index="date", columns="series", values="value")
    f, ax = fig(7.2, 3.0)
    q = [d.strftime("%YQ") + str((d.month - 1) // 3 + 1) for d in sh.index]
    ax.plot(q, sh.cofer_usd, color=NAVY, marker="o", label="USD")
    for i, v in enumerate(sh.cofer_usd):
        if not np.isnan(v):
            ax.text(i, v + 0.12, f"{v:.2f}", ha="center", fontsize=8, color=NAVY)
    ax.set_ylim(56.0, 57.8)
    ax.set_title("Dollar share of FX reserves: drifting, not collapsing")
    ax.set_ylabel("% of allocated reserves")
    save(f, "g_cofer", "IMF COFER data briefs (Dec 2025, Mar, Jul, Sep 2026). Peak was ~72% in 2001")
    table(sh, "cofer_shares")
