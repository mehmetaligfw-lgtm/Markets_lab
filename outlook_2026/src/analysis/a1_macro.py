"""Macro: inflation, rates, the Fed path, oil pass-through and the dollar."""
import numpy as np
import pandas as pd

from ..common import (BLUE, GREY, INK, MUTED, NAVY, ORANGE, RED, AQUA, VIOLET,
                      YELLOW, cseries, curated, date_axis, end_label, fig,
                      metric, raw, save, table)


def us_cpi() -> pd.Series:
    c = raw("us_cpi_monthly.csv", parse_dates=["Date"]).set_index("Date")["Index"]
    c = c.asfreq("MS")  # Oct 2025 is missing (shutdown), keep it NaN
    return (c / c.shift(12) - 1) * 100


def us10y() -> pd.Series:
    return raw("us10y_monthly.csv", parse_dates=["Date"]).set_index("Date")["Rate"]


def brent_daily() -> pd.Series:
    return raw("brent_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"]


def dollar_index() -> pd.Series:
    """Equal-weight USD vs six majors from the Fed H.10 mirror (log-average)."""
    fx = raw("fx_daily.csv", parse_dates=["Date"])
    fx = fx.pivot_table(index="Date", columns="Country", values="Exchange rate")
    # This mirror quotes every currency as foreign units per USD
    cols = {"Euro": 1, "United Kingdom": 1, "Japan": 1, "Switzerland": 1,
            "Canada": 1, "Sweden": 1}
    fx = fx[list(cols)].dropna()
    logs = sum(np.log(fx[c]) * s for c, s in cols.items()) / len(cols)
    idx = np.exp(logs - logs.loc["2020-01-02":].iloc[0]) * 100
    return idx


def run():
    # ---------------------------------------------------- CPI vs 10y vs real
    cpi = us_cpi()
    y10 = us10y()
    df = pd.concat({"cpi": cpi, "y10": y10}, axis=1).loc["2015":]
    df["real"] = df.y10 - df.cpi
    f, ax = fig()
    ax.plot(df.index, df.cpi, color=ORANGE, label="US CPI, % y/y")
    ax.plot(df.index, df.y10, color=BLUE, label="US 10-year yield, %")
    ax.fill_between(df.index, df.real, 0, color=GREY, alpha=0.25, lw=0,
                    label="Real 10y (yield minus CPI)")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.legend(loc="upper left", ncol=3)
    ax.set_title("Inflation came back, and the bond market noticed")
    date_axis(ax, "%Y")
    save(f, "g_cpi_10y_real", "BLS CPI-U via github.com/datasets/cpi-us; Fed H.15 10y via datasets/bond-yields-us-10y; Markets Lab")
    last = df.dropna().iloc[-1]
    metric("us_cpi_yoy_last", float(cpi.dropna().iloc[-1]))
    metric("us_cpi_last_month", str(cpi.dropna().index[-1].date()))
    metric("us10y_last_monthly", float(y10.iloc[-1]))
    metric("us_real10y_last", float(last.real))
    metric("us_cpi_yoy_dec2025", float(cpi.loc["2025-12-01"]))
    metric("us_cpi_peak_2026", float(cpi.loc["2026"].max()))

    # ---------------------------------------------------- Fed path
    steps = cseries("us_fed_upper")
    path = pd.Series({pd.Timestamp("2025-01-01"): 4.50, pd.Timestamp("2025-09-17"): 4.25,
                      pd.Timestamp("2025-10-29"): 4.00, **steps.to_dict(),
                      pd.Timestamp("2026-12-14"): 4.25})
    f, ax = fig()
    ax.step(path.index, path.values, where="post", color=NAVY, label="Fed funds upper bound")
    sep = pd.Series({pd.Timestamp("2027-12-31"): 4.625, pd.Timestamp("2028-12-31"): 4.1,
                     pd.Timestamp("2029-12-31"): 3.6})
    ax.plot([pd.Timestamp("2026-12-14")] + list(sep.index), [4.125] + list(sep.values),
            ls="--", color=ORANGE, marker="o", ms=5, label="Dec 2026 SEP median (midpoint)")
    for d, v in sep.items():
        end_label(ax, d, v, f"{v:.2f}%", ORANGE, dx=-14, dy=10)
    ax.axhline(3.4, color=GREY, ls=":", lw=1.2)
    ax.text(pd.Timestamp("2029-12-31"), 3.3, "longer-run median 3.4%", color=MUTED, fontsize=8, ha="right")
    for d, txt in [("2026-05-22", "Warsh sworn in"), ("2026-09-16", "1st hike since 2023"),
                   ("2026-12-09", "2nd hike")]:
        ax.axvline(pd.Timestamp(d), color=GREY, lw=0.8)
        ax.text(pd.Timestamp(d), 3.95, txt, fontsize=7.5, color=MUTED, rotation=90, va="top", ha="right")
    ax.set_ylim(3.2, 5.0)
    ax.legend(loc="upper left")
    ax.set_title("From cutting to hiking in nine months")
    date_axis(ax, "%b %y", 6)
    save(f, "g_fed_path", "Federal Reserve statements and Dec 9 2026 SEP; 2027 point is the two-hike median implied path")

    # ---------------------------------------------------- oil -> CPI pass-through
    b = brent_daily().resample("MS").mean()
    by = (b / b.shift(12) - 1) * 100
    d = pd.concat({"brent": by, "cpi": cpi}, axis=1).loc["2000":].dropna()
    res = []
    for lag in range(0, 7):
        x = d.brent.shift(lag)
        ok = x.notna()
        beta = np.polyfit(x[ok], d.cpi[ok], 1)[0]
        r = np.corrcoef(x[ok], d.cpi[ok])[0, 1]
        res.append((lag, beta, r))
    rt = pd.DataFrame(res, columns=["lag_months", "beta_pp_per_pct", "corr"]).set_index("lag_months")
    table(rt, "oil_cpi_passthrough")
    best = rt["corr"].idxmax()
    metric("oil_cpi_best_lag", int(best))
    metric("oil_cpi_beta_best", float(rt.loc[best, "beta_pp_per_pct"]))
    metric("oil_cpi_corr_best", float(rt.loc[best, "corr"]))
    # Delta-CPI implied by 2026 Brent move
    b26 = b.loc["2026"].mean()
    b25 = b.loc["2025"].mean()
    metric("brent_avg_2025", float(b25))
    metric("brent_avg_2026", float(b26))

    f, ax = fig()
    ax.scatter(d.brent.shift(best), d.cpi, s=10, color=BLUE, alpha=0.35, label="Monthly obs. 2000 to 2026")
    rec = d.loc["2026"]
    ax.scatter(rec.brent.shift(0), rec.cpi, s=28, color=ORANGE, label="2026", zorder=3)
    xs = np.linspace(-70, 160, 50)
    ok = d.brent.shift(best).notna()
    k, c0 = np.polyfit(d.brent.shift(best)[ok], d.cpi[ok], 1)
    ax.plot(xs, k * xs + c0, color=NAVY, lw=1.5, label=f"Fit: +{k*10:.2f}pp CPI per +10% oil (lag {best}m)")
    ax.set_xlabel("Brent, % y/y")
    ax.set_ylabel("US CPI, % y/y")
    ax.legend(loc="upper left")
    ax.set_title("Oil still moves the CPI print, just not one for one")
    save(f, "g_oil_cpi", "EIA Brent spot and BLS CPI via github.com/datasets; Markets Lab regression")

    # ---------------------------------------------------- dollar
    dx = dollar_index()
    dx26 = dx.loc["2025-12-31":]
    metric("usd_idx_ytd", float((dx26.iloc[-1] / dx26.iloc[0] - 1) * 100))
    metric("usd_idx_min_2026", float(dx.loc["2026"].min()))
    metric("usd_idx_min_2026_date", str(dx.loc["2026"].idxmin().date()))
    metric("usd_idx_rebound_from_low", float((dx.iloc[-1] / dx.loc["2026"].min() - 1) * 100))
    metric("usd_idx_2025_change", float((dx.loc[:"2025-12-31"].iloc[-1] / dx.loc[:"2024-12-31"].iloc[-1] - 1) * 100))
    f, ax = fig()
    s = dx.loc["2024":]
    ax.plot(s.index, s.values, color=NAVY)
    ax.axvline(pd.Timestamp("2026-02-28"), color=RED, lw=0.9)
    ax.text(pd.Timestamp("2026-03-05"), s.max(), "Iran war starts", color=RED, fontsize=8, va="top")
    end_label(ax, s.index[-1], s.iloc[-1], f"{s.iloc[-1]:.1f}", NAVY)
    ax.set_title("The dollar: 2025's big loser bounced back in 2026")
    ax.set_ylabel("Index, Jan 2020 = 100")
    date_axis(ax, "%b %y", 6)
    save(f, "g_dollar", "Fed H.10 rates via github.com/datasets/exchange-rates; equal-weight vs EUR, JPY, GBP, CHF, CAD, SEK; Markets Lab")

    # ---------------------------------------------------- central bank table
    cb = pd.DataFrame([
        ["Federal Reserve", "3.50-3.75%", "4.00-4.25%", "+50bp", "Two hikes (Sep, Dec); SEP median shows two more in 2027"],
        ["ECB (deposit)", "2.00%", "2.50%", "+50bp", "Hiked in June and September on energy pass-through"],
        ["Bank of Japan", "0.75%", "1.25%", "+50bp", "Highest policy rate in 31 years"],
        ["Bank of England", "3.75%", "3.75%", "0bp", "On hold all year, split votes"],
        ["TCMB (1w repo)", "38.0%", "36.0%", "-200bp", "Cut in Jan and Oct, paused through the war months"],
    ], columns=["Central bank", "End 2025", "Now", "2026 change", "What happened"])
    table(cb.set_index("Central bank"), "central_banks_2026")
