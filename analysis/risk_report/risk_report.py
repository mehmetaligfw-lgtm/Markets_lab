"""Risk report for the three trade ideas, treated as one small book.

Steps
1. Read book.csv from the trade ideas script (exposures per 1.00 move in each risk factor).
2. Build daily factor moves since Dec 2023: change in 2y yield (in %), log change in USD/TRY,
   log change in gold. The TRY position also earns its daily carry.
3. Historical P&L of today's book on every past day, then 1 day VaR and expected shortfall
   at 95% and 99% (historical and parametric), and each position's share of the VaR.
4. Stress tests on real episodes from the data plus two hypothetical ones.
5. A simple backtest: rolling 250 day historical VaR against next day P&L.

Run after trade_ideas.py, from the repo root:  python analysis/risk_report/risk_report.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from marketslab import options, plotting, risk  # noqa: E402
from marketslab.data import load_market_data  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"
plotting.setup()

LABELS = {"ust2y": "Long US 2y", "usdtry": "Long TRY carry", "gold": "Gold call spread"}


def run():
    book = pd.read_csv(ROOT / "analysis" / "trade_ideas" / "book.csv")
    exp = dict(zip(book.exposure_name, book.exposure_value))
    daily_carry = float(book.loc[book.exposure_name == "usdtry", "daily_carry"].iloc[0])

    d = load_market_data()
    f = pd.DataFrame({
        "ust2y": d["ust2y"].diff(),
        "usdtry": np.log(d["usdtry"]).diff(),
        "gold": np.log(d["gold"]).diff(),
    }).dropna()

    pnl_by_pos = f.mul(pd.Series(exp))
    pnl_by_pos["usdtry"] += daily_carry
    pnl = pnl_by_pos.sum(axis=1)

    res = {}
    for lvl in (0.95, 0.99):
        res[f"hist_var_{int(lvl*100)}"] = risk.historical_var(pnl, lvl)
        res[f"hist_es_{int(lvl*100)}"] = risk.expected_shortfall(pnl, lvl)
    cov = f.cov().values
    w = np.array([exp[c] for c in f.columns])
    res["param_var_99"] = risk.parametric_var(w, cov, 0.99)
    res["sum_standalone_var_99"] = sum(risk.historical_var(pnl_by_pos[c], 0.99) for c in f.columns)
    comp = pd.Series(risk.component_var(w, cov, 0.99), index=f.columns)
    corr = f.corr()
    # same-direction view: what do my positions make when the Fed sounds dovish (2y down)?
    pos_corr = pnl_by_pos.corr()

    # stress tests: real windows from the data, applied to today's book
    def window(a, b):
        lvl = d.loc[a:b]
        return {"ust2y": lvl["ust2y"].dropna().iloc[-1] - lvl["ust2y"].dropna().iloc[0],
                "usdtry": np.log(lvl["usdtry"].dropna().iloc[-1] / lvl["usdtry"].dropna().iloc[0]),
                "gold": np.log(lvl["gold"].dropna().iloc[-1] / lvl["gold"].dropna().iloc[0])}

    shocks = {
        "Lira shock, 18-21 Mar 2025": window("2025-03-18", "2025-03-21"),
        "Oil spike, Mar 2026": window("2026-02-27", "2026-03-31"),
        "Fed hike week, Sep 2026": window("2026-09-11", "2026-09-18"),
        "Gold slide, Jun 2026": window("2026-05-29", "2026-06-30"),
        "Hypothetical: hawkish Fed +50bp, gold -8%": {"ust2y": 0.50, "usdtry": 0.0, "gold": -0.08},
        "Hypothetical: 20% overnight devaluation": {"ust2y": 0.0, "usdtry": np.log(1.20), "gold": 0.0},
    }
    stress = risk.stress_test({k: v for k, v in exp.items() if k != "gold"}, shocks)
    # gold leg: full revaluation of the call spread, so the loss can never exceed the premium
    g = book.loc[book.exposure_name == "gold"].iloc[0]

    def spread_value(spot_px):
        c = lambda k: options.black76(spot_px, k, g.opt_T, g.opt_r, g.opt_vol, "call")
        return (c(g.opt_k1) - c(g.opt_k2)) * g.opt_oz

    v0 = spread_value(g.opt_spot)
    for name, shock in shocks.items():
        stress[name] += spread_value(g.opt_spot * np.exp(shock["gold"])) - v0

    # VaR backtest
    roll = pnl.rolling(250).apply(lambda x: -np.quantile(x, 0.01), raw=True).shift(1)
    breaches, n = risk.kupiec_breaches(pnl, roll)

    # ---------------------------------------------------- charts
    fig, ax = plt.subplots()
    ax.hist(pnl / 1000, bins=60, color=plotting.NAVY, alpha=0.8)
    for key, col, lab in [("hist_var_95", plotting.TEAL, "95% VaR"), ("hist_var_99", plotting.ORANGE, "99% VaR"),
                          ("hist_es_99", plotting.RED, "99% ES")]:
        ax.axvline(-res[key] / 1000, color=col, ls="--", lw=1.4)
        ax.text(-res[key] / 1000, ax.get_ylim()[1] * (0.92 if "95" in key else 0.8 if "VaR" in lab else 0.68),
                f" {lab} ${res[key]/1000:.0f}k", color=col, fontsize=9)
    ax.set_xlabel("Daily P&L of today's book, $k")
    ax.set_ylabel("Number of days")
    ax.set_title("One day VaR of the three-idea book")
    plotting.source_note(fig, f"Historical simulation, {len(pnl)} days since Dec 2023, today's exposures held constant (delta only for the gold options).")
    plotting.save(fig, OUT / "01_pnl_distribution.png")

    fig, ax = plt.subplots()
    labels = [LABELS[c] for c in comp.index]
    cols = [plotting.NAVY, plotting.TEAL, plotting.GOLD]
    ax.barh(labels, comp.values / 1000, color=cols)
    for i, v in enumerate(comp.values):
        ax.text(v / 1000 + 0.2, i, f"${v/1000:.1f}k ({v/comp.sum():.0%})", va="center", fontsize=9.5)
    ax.set_xlabel("Contribution to 99% parametric VaR, $k")
    ax.set_title("Where the risk comes from")
    ax.set_xlim(0, comp.max() / 1000 * 1.35)
    plotting.source_note(fig, f"Component VaR. Total ${comp.sum()/1000:.1f}k. Correlation of 2y and gold P&L: {pos_corr.loc['ust2y','gold']:+.2f}.")
    plotting.save(fig, OUT / "02_component_var.png")

    fig, ax = plt.subplots()
    s = stress.sort_values()
    ax.barh(s.index, s.values / 1000, color=[plotting.RED if v < 0 else plotting.TEAL for v in s.values])
    for i, v in enumerate(s.values):
        lab = f"-${-v/1000:,.0f}k" if v < 0 else f"${v/1000:,.0f}k"
        ax.text(v / 1000 + (1 if v >= 0 else -1), i, lab, va="center",
                ha="left" if v >= 0 else "right", fontsize=9.5)
    ax.axvline(0, color="black", lw=0.6)
    ax.set_xlabel("P&L of today's book, $k")
    ax.set_title("Stress tests: the devaluation is the one to watch")
    lo, hi = s.min() / 1000, s.max() / 1000
    ax.set_xlim(lo * 1.35, max(hi * 1.35, 20))
    plotting.source_note(fig, "Real windows replay the actual moves in the data on today's positions. Gold call spread fully revalued (Black-76), time decay ignored.")
    plotting.save(fig, OUT / "03_stress_tests.png")

    fig, ax = plt.subplots()
    ax.plot(pnl.index, pnl / 1000, color=plotting.GREY, lw=0.8, label="Daily P&L")
    ax.plot(roll.index, -roll / 1000, color=plotting.ORANGE, lw=1.5, label="Rolling 99% VaR (250 days)")
    hit = pnl < -roll
    ax.scatter(pnl.index[hit], pnl[hit] / 1000, color=plotting.RED, zorder=3, s=18, label=f"Breaches: {breaches} of {n}")
    ax.set_ylabel("$k")
    ax.set_title("VaR backtest")
    ax.legend(loc="lower left")
    plotting.source_note(fig, f"At 99% we expect about {0.01*n:.1f} breaches in {n} days.")
    plotting.save(fig, OUT / "04_var_backtest.png")

    out = pd.Series(res)
    out["var_breaches"] = breaches
    out["var_days"] = n
    out["corr_ust2y_gold_pnl"] = pos_corr.loc["ust2y", "gold"]
    out["corr_ust2y_usdtry_pnl"] = pos_corr.loc["ust2y", "usdtry"]
    out["corr_usdtry_gold_pnl"] = pos_corr.loc["usdtry", "gold"]
    out.to_csv(HERE / "summary.csv", header=["value"])
    stress.to_csv(HERE / "stress_tests.csv", header=["pnl_usd"])
    comp.to_csv(HERE / "component_var.csv", header=["usd"])
    return out, stress, comp, corr


if __name__ == "__main__":
    out, stress, comp, corr = run()
    print(out.round(2).to_string())
    print(stress.round(0).to_string())
    print(comp.round(0).to_string())
    print(corr.round(2))
