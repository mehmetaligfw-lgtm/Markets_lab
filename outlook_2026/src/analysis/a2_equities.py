"""Equities: where the S&P sits on valuation, what CAPE says about the next decade,
how 2026's correction compares, and the AI capex cycle."""
import numpy as np
import pandas as pd

from ..common import (AQUA, BLUE, GREY, MUTED, NAVY, ORANGE, RED, VIOLET,
                      cseries, date_axis, end_label, fig, metric, raw, save, table)


def shiller() -> pd.DataFrame:
    d = raw("spx_shiller_monthly.csv", parse_dates=["Date"]).set_index("Date")
    return d


def run():
    d = shiller()
    cape = d["PE10"].dropna()
    now = cape.iloc[-1]
    pct = (cape < now).mean() * 100
    metric("cape_now", float(now))
    metric("cape_now_date", str(cape.index[-1].date()))
    metric("cape_percentile", float(pct))
    metric("cape_2026_peak", float(cape.loc["2026"].max()))
    metric("cape_2026_peak_date", str(cape.loc["2026"].idxmax().date()))
    metric("cape_1999_peak", float(cape.loc["1999":"2000"].max()))
    metric("cape_median", float(cape.median()))

    # ------------------------------------------------- CAPE history
    f, ax = fig()
    ax.plot(cape.index, cape.values, color=NAVY, lw=1.4)
    ax.axhline(cape.median(), color=GREY, ls="--", lw=1)
    ax.text(pd.Timestamp("1940-01-01"), cape.median() - 3.2, f"long-run median {cape.median():.1f}", color=MUTED, fontsize=8)
    for d0, lab in [("1929-09-01", "1929"), ("2000-01-01", "2000"), ("2021-11-01", "2021")]:
        v = cape.loc[d0]
        ax.annotate(lab, (pd.Timestamp(d0), v), xytext=(-8, 8), textcoords="offset points",
                    fontsize=8, color=MUTED)
    end_label(ax, cape.index[-1], now, f"{now:.1f}", ORANGE)
    ax.scatter([cape.index[-1]], [now], color=ORANGE, zorder=3, s=20)
    ax.set_title("Shiller CAPE: the second-most expensive market in 145 years")
    date_axis(ax, "%Y")
    save(f, "g_cape_history", "Robert Shiller data via github.com/datasets/s-and-p-500; Markets Lab")

    # ------------------------------------------------- CAPE -> 10y forward real return
    rp = d["Real Price"]
    rdiv = d["Real Dividend"].ffill()
    # real total return index (monthly reinvested dividends)
    tr = (rp + rdiv / 12).div(rp.shift(1)).fillna(1).cumprod()
    fwd = (tr.shift(-120) / tr) ** (1 / 10) - 1
    x = pd.concat({"cape": cape, "fwd": fwd * 100}, axis=1).dropna()
    x = x.loc["1881":]
    k, c0 = np.polyfit(np.log(x.cape), x.fwd, 1)
    pred = k * np.log(now) + c0
    resid = x.fwd - (k * np.log(x.cape) + c0)
    se = resid.std()
    r2 = np.corrcoef(np.log(x.cape), x.fwd)[0, 1] ** 2
    metric("cape_fwd_pred_real", float(pred))
    metric("cape_fwd_resid_sd", float(se))
    metric("cape_fwd_r2", float(r2))
    metric("cape_fwd_n", int(len(x)))
    # what happened historically when CAPE > 35
    hi = x[x.cape > 30]
    metric("cape_gt30_obs", int(len(hi)))
    metric("cape_gt30_avg_fwd", float(hi.fwd.mean()))
    metric("cape_gt30_min_fwd", float(hi.fwd.min()))
    metric("cape_gt30_max_fwd", float(hi.fwd.max()))

    f, ax = fig()
    ax.scatter(x.cape, x.fwd, s=6, color=BLUE, alpha=0.3, label="Month-end CAPE vs next 10y real return")
    xs = np.linspace(x.cape.min(), 45, 100)
    ax.plot(xs, k * np.log(xs) + c0, color=NAVY, lw=1.6, label=f"Log fit (R² {r2:.2f})")
    ax.fill_between(xs, k * np.log(xs) + c0 - se, k * np.log(xs) + c0 + se, color=NAVY, alpha=0.08, lw=0)
    ax.axvline(now, color=ORANGE, lw=1.2)
    ax.scatter([now], [pred], color=ORANGE, s=40, zorder=3)
    ax.annotate(f"Today: CAPE {now:.1f}\nimplied {pred:.1f}% real p.a.",
                (now, pred), xytext=(-110, -38), textcoords="offset points", fontsize=8.5,
                color=ORANGE, fontweight="semibold")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("CAPE at start")
    ax.set_ylabel("Next 10y real total return, % p.a.")
    ax.legend(loc="upper right")
    ax.set_title("Starting valuations have been a decent (not perfect) guide")
    save(f, "g_cape_fwd", "Shiller data 1881 to 2016 start dates; Markets Lab regression")

    # ------------------------------------------------- excess CAPE yield
    cpi_idx = d["Consumer Price Index"]
    infl = (cpi_idx / cpi_idx.shift(12) - 1) * 100
    real10 = d["Long Interest Rate"] - infl.rolling(120, min_periods=60).mean()
    ecy = (100 / cape - real10).dropna()
    metric("ecy_now", float(ecy.iloc[-1]))
    metric("ecy_percentile", float((ecy < ecy.iloc[-1]).mean() * 100))
    f, ax = fig()
    s = ecy.loc["1950":]
    ax.plot(s.index, s.values, color=VIOLET, lw=1.3)
    ax.axhline(0, color=MUTED, lw=0.8)
    end_label(ax, s.index[-1], s.iloc[-1], f"{s.iloc[-1]:.1f}%", VIOLET)
    ax.set_title("Excess CAPE yield: what stocks pay you over real bonds")
    ax.set_ylabel("Earnings yield minus real 10y, pp")
    date_axis(ax, "%Y")
    save(f, "g_ecy", "Shiller data; real yield uses trailing 10y average inflation (Shiller convention); Markets Lab")

    # ------------------------------------------------- 2026 path + correction context
    spx = d["SP500"].loc["2024":]
    anchors = cseries("us_spx")
    f, ax = fig()
    ax.plot(spx.index, spx.values, color=NAVY, label="S&P 500, monthly average")
    ax.scatter(anchors.index, anchors.values, color=ORANGE, zorder=3, s=26, label="Key closes")
    labels = {"2026-10-06": ("Record close 7,819", (-95, 4)),
              "2026-11-20": ("Correction low 6,910", (-112, -6)),
              "2026-12-11": ("11 Dec: 7,066", (6, -2))}
    for dt, (lab, off) in labels.items():
        v = anchors.loc[dt]
        ax.annotate(lab, (pd.Timestamp(dt), v), xytext=off,
                    textcoords="offset points", fontsize=8, color=ORANGE)
    ax.axvspan(pd.Timestamp("2026-02-28"), pd.Timestamp("2026-04-15"), color=RED, alpha=0.06)
    ax.text(pd.Timestamp("2026-03-03"), spx.min(), "war shock", fontsize=8, color=RED)
    ax.legend(loc="upper left")
    ax.set_title("A good year that turned into a coin flip in six weeks")
    date_axis(ax, "%b %y", 6)
    save(f, "g_spx_2026", "Shiller monthly averages via github.com/datasets; closes from AP/Reuters reports")
    peak, trough = anchors.loc["2026-10-06"], anchors.loc["2026-11-20"]
    metric("spx_peak_to_trough", float((trough / peak - 1) * 100))
    metric("spx_off_peak_now", float((anchors.iloc[-1] / peak - 1) * 100))

    # historical: after the S&P first closes 10%+ below a high (monthly real price)
    p = d["SP500"]
    dd = p / p.cummax() - 1
    first = dd[(dd <= -0.10) & (dd.shift(1) > -0.10)]
    f12 = (p.shift(-12) / p - 1).reindex(first.index).dropna() * 100
    metric("corr_events", int(len(f12)))
    metric("corr_fwd12_median", float(f12.median()))
    metric("corr_fwd12_hit", float((f12 > 0).mean() * 100))
    table(f12.to_frame("fwd_12m_pct"), "spx_after_10pct_drawdown")

    # ------------------------------------------------- AI capex
    capex = pd.Series({"2025": 410, "2026e": 725, "2027e*": 1000})
    metric("ai_capex_growth_2026", float((725 / 410 - 1) * 100))
    f, ax = fig(7.2, 3.2)
    cols = [BLUE, ORANGE, AQUA]
    bars = ax.bar(capex.index, capex.values, color=cols, width=0.58)
    for b_, v in zip(bars, capex.values):
        ax.text(b_.get_x() + b_.get_width() / 2, v + 15, f"${v:,.0f}bn", ha="center",
                fontsize=9, fontweight="semibold", color=NAVY)
    ax.set_ylim(0, 1150)
    ax.set_title("Hyperscaler capex: the biggest private build-out since the railways")
    ax.set_ylabel("USD bn")
    save(f, "g_ai_capex", "2025 and 2026: Big 4 (FT via Tom's Hardware); 2027* Moody's for six hyperscalers incl. Oracle, CoreWeave")
