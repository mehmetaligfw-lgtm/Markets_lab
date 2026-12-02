"""Three trade ideas, written up the way a junior would pitch them on a desk.

1. Long US 2y Treasury into the 9 December FOMC (the market already prices a lot of hikes)
2. Long TRY carry for 3 months, sized for a shock (the forward has overcharged for 3 years)
3. Gold 3 month call spread (defined risk bounce after a 30% fall)

For each idea the script computes entry, target, stop, carry, the P&L at target and stop,
and saves one chart per idea plus `book.csv`, which the risk report script reads.
Prices are the snapshot in data/raw (closing levels on or before 2 Dec 2026).

Run from the repo root:  python analysis/trade_ideas/trade_ideas.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from marketslab import curves, fixed_income as fi, fx, options, plotting  # noqa: E402
from marketslab.data import daily_policy_rates, load_market_data  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"
plotting.setup()


def ust2y_idea(d, rates):
    y = d["ust2y"].dropna()
    ff_upper = rates["FED"].reindex(y.index)
    ff_mid = ff_upper - 0.00125
    y0 = y.iloc[-1] / 100
    face = 10_000_000
    coupon = round(y0 * 100 * 8) / 8 / 100  # [A] on the run 2y, coupon rounded to 1/8 near the yield
    price0 = fi.bond_price(coupon, 2, y0)
    dv01 = fi.dv01(coupon, 2, y0) * face / 100
    avg, end, change_bp = curves.implied_policy_path(y0, ff_mid.iloc[-1])
    target, stop = y0 - 0.0035, y0 + 0.0025
    pnl_target = (fi.bond_price(coupon, 2, target) - price0) * face / 100
    pnl_stop = (fi.bond_price(coupon, 2, stop) - price0) * face / 100
    repo = 0.0395                        # [A] overnight funding close to fed funds
    carry_3m = (y0 - repo) * face * 0.25

    fig, ax = plt.subplots()
    ax.plot(y.index, y, color=plotting.NAVY, lw=1.5, label="US 2y Treasury yield")
    ax.step(ff_mid.index, ff_mid * 100, color=plotting.ORANGE, lw=1.5, where="post", label="Fed funds (mid of range)")
    ax.fill_between(y.index, ff_mid * 100, y, where=y > ff_mid * 100, color=plotting.ORANGE, alpha=0.12)
    ax.annotate(f"2y {y0:.2%}\nfunds {ff_mid.iloc[-1]:.2%}", xy=(y.index[-1], y0 * 100),
                xytext=(-120, 30), textcoords="offset points", fontsize=9,
                arrowprops=dict(arrowstyle="-", color=plotting.GREY))
    ax.set_title(f"The 2y sits {(y0 - ff_mid.iloc[-1]) * 1e4:.0f}bp above fed funds: a lot of hiking is priced")
    ax.set_ylabel("%")
    ax.legend(loc="lower left")
    plotting.source_note(fig, "Source: FRED (DGS2), Federal Reserve statements. Shaded area: 2y above the policy rate.")
    plotting.save(fig, OUT / "01_ust2y_vs_funds.png")

    return dict(idea="Long US 2y", instrument=f"UST 2y, {coupon:.3%} coupon", size=f"${face/1e6:.0f}m face",
                entry=f"{y0:.2%}", target=f"{target:.2%}", stop=f"{stop:.2%}",
                pnl_target=pnl_target, pnl_stop=pnl_stop, carry_3m=carry_3m,
                exposure_name="ust2y", exposure_value=-dv01 * 100, exposure_unit="USD per 1.00 change in yield (%)",
                note=f"DV01 ${dv01:,.0f}. Rough read: 2y implies policy near {end:.2%} in two years ({change_bp:+.0f}bp).")


def carry_idea(d, rates):
    spot = d["usdtry"].dropna()
    r = rates.reindex(spot.index)
    s0, r_try, r_usd = spot.iloc[-1], r["TCMB"].iloc[-1], r["FED"].iloc[-1]
    t = 0.25
    fwd = fx.forward_rate(s0, r_try, r_usd, t)
    notional = 1_000_000
    bt = fx.rolling_forward_hedge(spot, r["TCMB"], r["FED"], 91, side="sell")
    bt["ret_pct"] = bt.hedge_gain / bt.spot_start * 100
    eq = (1 + bt.ret_pct / 100).cumprod()
    sharpe = bt.ret_pct.mean() / bt.ret_pct.std() * 2
    stop_level = s0 * 1.06
    # the stop is checked on a mark to market basis: a 6% jump one week after entry
    pnl_stop = fx.carry_return(s0, stop_level, r_try, r_usd, 7 / 365) * notional
    pnl_flat_spot = fx.carry_return(s0, s0, r_try, r_usd, t) * notional
    pnl_trend = fx.carry_return(s0, s0 * (1 + bt.realised_move_pct.mean() / 100), r_try, r_usd, t) * notional
    pnl_shock = fx.carry_return(s0, s0 * 1.20, r_try, r_usd, 1 / 365) * notional  # marked the next day

    fig, ax = plt.subplots()
    ax.plot(bt.end, (eq - 1) * 100, marker="o", color=plotting.TEAL, lw=2, label="Long TRY carry, rolled every 3 months")
    ax2 = ax.twinx()
    ax2.plot(spot.index, spot, color=plotting.GREY, lw=1, alpha=0.8, label="USD/TRY (right)")
    ax2.grid(False)
    ax2.spines["right"].set_visible(True)
    ax.set_ylabel("Cumulative return on USD notional, %")
    ax2.set_ylabel("USD/TRY")
    ax.set_title(f"USD/TRY rose {spot.iloc[-1]/spot.iloc[0]-1:.0%} and the carry still made money")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left")
    plotting.source_note(fig, f"Quarterly returns: hit rate {(bt.ret_pct>0).mean():.0%}, average {bt.ret_pct.mean():.1f}% per quarter, Sharpe about {sharpe:.1f}. Policy rates as funding/deposit proxy.")
    plotting.save(fig, OUT / "02_try_carry.png")

    return dict(idea="Long TRY carry (3m)", instrument="Sell USD/TRY 3m forward (NDF)", size=f"${notional/1e6:.0f}m",
                entry=f"spot {s0:.2f}, fwd {fwd:.2f}", target=f"hold to expiry; makes money below {fwd:.2f}",
                stop=f"spot above {stop_level:.2f} (+6%) at any time",
                pnl_target=pnl_trend, pnl_stop=pnl_stop, carry_3m=pnl_flat_spot,
                exposure_name="usdtry", exposure_value=-notional, exposure_unit="USD per 1.00 log move in USD/TRY",
                note=f"Breakeven {fwd:.2f} (+{fwd/s0-1:.1%}). A 20% overnight devaluation would cost about ${-pnl_shock:,.0f} marked to market.",
                daily_carry=(r_try - r_usd) / 365 * notional)


def gold_idea(d, rates):
    g = d["gold"].dropna()
    g0 = g.iloc[-1]
    vol = np.log(g).diff().dropna()[-63:].std() * np.sqrt(252)
    T, r = 0.25, rates["FED"].iloc[-1]
    k1, k2 = round(g0 / 50) * 50 + 50, round(g0 / 50) * 50 + 450
    c1 = options.black76(g0, k1, T, r, vol, "call")
    c2 = options.black76(g0, k2, T, r, vol, "call")
    cost_oz = c1 - c2
    budget = 50_000
    oz = round(budget / cost_oz / 10) * 10
    g1 = options.greeks(g0, k1, T, r, vol, "call", b=0.0)
    g2 = options.greeks(g0, k2, T, r, vol, "call", b=0.0)
    delta = (g1["delta"] - g2["delta"]) * oz
    pnl_max = (k2 - k1 - cost_oz) * oz
    peak = g.max()

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw=dict(width_ratios=[1.6, 1]))
    ax = axes[0]
    ax.plot(g.index, g, color=plotting.GOLD, lw=1.5)
    ax.axhline(k1, color=plotting.TEAL, ls="--", lw=1)
    ax.axhline(k2, color=plotting.NAVY, ls="--", lw=1)
    ax.text(g.index[10], k1 - 170, f"long call {k1:,.0f}", color=plotting.TEAL, fontsize=9)
    ax.text(g.index[10], k2 + 60, f"short call {k2:,.0f}", color=plotting.NAVY, fontsize=9)
    ax.set_title(f"Gold: {g0/peak-1:.0%} from the {g.idxmax():%b %Y} peak")
    import matplotlib.dates as mdates
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_ylabel("USD per oz")
    ax = axes[1]
    s = np.linspace(g0 * 0.85, g0 * 1.25, 200)
    payoff = (np.clip(s - k1, 0, None) - np.clip(s - k2, 0, None) - cost_oz) * oz
    ax.plot(s, payoff / 1000, color=plotting.NAVY, lw=2)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_title("P&L at expiry, $k")
    ax.set_xlabel("Gold in 3 months")
    plotting.source_note(fig, f"Black-76, vol {vol:.0%} (3 month realised), {oz:,.0f} oz, cost ${cost_oz*oz:,.0f}. Source: Yahoo Finance (GC=F).")
    plotting.save(fig, OUT / "03_gold_call_spread.png")

    return dict(idea="Gold 3m call spread", instrument=f"Buy {k1:,.0f} / sell {k2:,.0f} calls", size=f"{oz:,.0f} oz",
                entry=f"gold {g0:,.0f}, cost ${cost_oz:,.0f}/oz", target=f"gold at or above {k2:,.0f}",
                stop="premium is the stop", pnl_target=pnl_max, pnl_stop=-cost_oz * oz, carry_3m=0.0,
                exposure_name="gold", exposure_value=delta * g0, exposure_unit="USD per 1.00 log move in gold (delta)",
                note=f"Delta about {delta:,.0f} oz today. Max loss is the premium.",
                opt_k1=k1, opt_k2=k2, opt_oz=oz, opt_vol=vol, opt_T=T, opt_r=r, opt_spot=g0)


def run():
    d = load_market_data()
    rates = daily_policy_rates(d.index)
    book = pd.DataFrame([ust2y_idea(d, rates), carry_idea(d, rates), gold_idea(d, rates)])
    book.to_csv(HERE / "book.csv", index=False)
    return book


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    pd.set_option("display.max_colwidth", 90)
    print(run().T.to_string())
