"""Marti: TL revenue against USD debt and USD capex. A hedge proposal.

What this script does, step by step
1. Rebuilds Marti's quarterly revenue in USD from press releases and converts it to TL
   with the average USD/TRY of each quarter, to separate real growth from the currency.
2. Stress tests one quarter of USD EBITDA against USD interest for a sudden lira move,
   with and without price pass-through.
3. Compares ways to protect the next 12 months of USD interest: rolling forwards,
   a USD call option, holding USD cash, or doing nothing. Uses the carry backtest since 2024.
4. Shows the same rolling forward backtest as the THY study, from the other side.
5. Saves charts to ./charts and key numbers to ./summary.csv.

Inputs are tagged [S] sourced or [A] assumed. See README.md for the list.
Run from the repo root:  python analysis/fx_hedge_marti/marti_hedge.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from marketslab import fx, options, plotting  # noqa: E402
from marketslab.data import daily_policy_rates, load_market_data  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "charts"
plotting.setup()

# ---------------------------------------------------------------- inputs
# quarterly revenue, USD m [S] (Q2'25 and Q4'25 derived from H1 and FY totals)
REVENUE_USD = pd.Series({
    "2025Q1": 6.023, "2025Q2": 14.3 - 6.023, "2025Q3": 24.73 / 2.281,
    "2025Q4": 39.241 - 14.3 - 24.73 / 2.281,
    "2026Q1": 15.427, "2026Q2": 19.99, "2026Q3": 24.73,
})
Q3_ADJ_EBITDA = 5.6        # [S] USD m
Q3_NET_FIN_EXPENSE = 3.7   # [S] USD m, includes PIK interest and other non cash items
CASH_INTEREST_Q = 4.030836 / 2  # [S] interest paid in H1'26 (6-K cash flow statement), per quarter
TL_TIME_DEPOSITS_JUN26 = 6.27   # [S] USD m equivalent held in TL time deposits at 38%, 30 Jun 2026 (6-K)
CASH_JUN26 = 12.50              # [S] USD m, 30 Jun 2026
LT_FIN_LIAB = 105.9        # [S] USD m at 30 Sep 2026
CASH = 15.2                # [S] USD m at 30 Sep 2026
CONVERSION_PRICE = 1.65    # [S] most of the convertible debt
USD_LINKED_COST_SHARE = 0.25  # [A] cloud, software, imported parts and vehicles
FX_VOL_ASSUMED = 0.18      # [A] near where USD/TRY implied vol was quoted in mid 2026 (above 30% in the Q1 sell-off)


def run():
    d = load_market_data()
    spot = d["usdtry"].dropna()
    rates = daily_policy_rates(spot.index)

    # ---------------------------------------------------- step 1: TL vs USD revenue
    q_avg = spot.resample("QE").mean()
    q_avg.index = q_avg.index.to_period("Q").astype(str)
    rev = pd.DataFrame({"usd_m": REVENUE_USD})
    rev["usdtry_avg"] = q_avg.reindex(rev.index)
    rev["try_m"] = rev.usd_m * rev.usdtry_avg
    rev["yoy_usd"] = rev.usd_m.pct_change(4)
    rev["yoy_try"] = rev.try_m.pct_change(4)

    # ---------------------------------------------------- step 2: shock scenarios
    R = REVENUE_USD["2026Q3"]
    C = R - Q3_ADJ_EBITDA
    shocks = [0.0, 0.10, 0.20, 0.30, 0.40]
    scen = []
    for s in shocks:
        no_pass = R / (1 + s) - (C * (1 - USD_LINKED_COST_SHARE) / (1 + s) + C * USD_LINKED_COST_SHARE)
        # half of the move passed through to prices within the quarter [A]
        half_pass = R / (1 + s / 2) - (C * (1 - USD_LINKED_COST_SHARE) / (1 + s) + C * USD_LINKED_COST_SHARE)
        row = dict(shock=s, ebitda_no_pass=no_pass, ebitda_half_pass=half_pass,
                   cover_no_pass=no_pass / Q3_NET_FIN_EXPENSE,
                   cover_cash_interest=no_pass / CASH_INTEREST_Q)
        # sensitivity to the USD-linked cost share, which Marti does not disclose
        for share in (0.15, 0.40):
            row[f"ebitda_usd_share_{int(share*100)}"] = R / (1 + s) - (C * (1 - share) / (1 + s) + C * share)
        scen.append(row)
    scen = pd.DataFrame(scen)

    # ---------------------------------------------------- step 3: hedge choices
    s0 = spot.iloc[-1]
    r_try, r_usd = rates["TCMB"].iloc[-1], rates["FED"].iloc[-1]
    annual_interest = CASH_INTEREST_Q * 4   # cash interest only; PIK is added to the notes
    fwd_1y = fx.forward_rate(s0, r_try, r_usd, 1.0)
    fwd_premium = fwd_1y / s0 - 1
    call_atmf = options.garman_kohlhagen(s0, fwd_1y, 1.0, r_try, r_usd, FX_VOL_ASSUMED, "call")
    k_otm = fwd_1y * 1.15
    call_otm = options.garman_kohlhagen(s0, k_otm, 1.0, r_try, r_usd, FX_VOL_ASSUMED, "call")
    call_otm_realvol = options.garman_kohlhagen(
        s0, k_otm, 1.0, r_try, r_usd,
        np.log(spot).diff().dropna()[-252:].std() * np.sqrt(252), "call")

    bt = fx.rolling_forward_hedge(spot, rates["TCMB"], rates["FED"], 91, side="buy")
    bt["hedge_gain_pct"] = bt.hedge_gain / bt.spot_start * 100

    # cost in TL of 12 months of interest under each choice, versus paying at spot as it comes
    # (simple: compare TL needed if USD/TRY ends the year at different levels)
    end_levels = np.linspace(s0, s0 * 1.8, 50)
    tl_unhedged = annual_interest * (s0 + end_levels) / 2   # paid evenly through the year
    tl_forward = np.full_like(end_levels, annual_interest * (s0 + fwd_1y) / 2)
    otm_cost_tl = annual_interest * call_otm
    tl_tail = annual_interest * (s0 + np.minimum(end_levels, k_otm)) / 2 + otm_cost_tl

    # ---------------------------------------------------- charts
    # 1. revenue in USD and TL
    fig, ax = plt.subplots()
    x = np.arange(len(rev))
    ax.bar(x, rev.usd_m, color=plotting.NAVY, width=0.55, label="Revenue, USD m (left)")
    for i, v in enumerate(rev.usd_m):
        ax.text(i, v + 0.4, f"{v:.1f}", ha="center", fontsize=9)
    ax.set_ylabel("USD m")
    ax2 = ax.twinx()
    ax2.plot(x, rev.try_m / 1000, color=plotting.ORANGE, marker="o", lw=2, label="Same revenue in TL bn (right)")
    ax2.set_ylabel("TL bn")
    ax2.spines["right"].set_visible(True)
    ax2.grid(False)
    ax.set_xticks(x, rev.index)
    ax.set_title("Marti earns in lira and reports in dollars")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left")
    plotting.source_note(fig, "Source: Marti press releases (quarterly revenue), Yahoo Finance USD/TRY quarterly average. Q2'25 and Q4'25 derived from H1 and FY totals.")
    plotting.save(fig, OUT / "01_revenue_usd_vs_try.png")

    # 2. interest coverage under shocks
    fig, ax = plt.subplots()
    xs = np.arange(len(scen))
    cols = [plotting.NAVY if v >= Q3_NET_FIN_EXPENSE else plotting.ORANGE for v in scen.ebitda_no_pass]
    ax.bar(xs, scen.ebitda_no_pass, 0.55, color=cols)
    for i, v in enumerate(scen.ebitda_no_pass):
        ax.text(i, v + 0.08, f"${v:.1f}m", ha="center", fontsize=9)
    ax.axhline(Q3_NET_FIN_EXPENSE, color=plotting.RED, ls="--", lw=1.2,
               label=f"Total financial expense incl. PIK interest, ${Q3_NET_FIN_EXPENSE}m a quarter")
    ax.axhline(CASH_INTEREST_Q, color=plotting.TEAL, ls="--", lw=1.2,
               label=f"Cash interest actually paid, about ${CASH_INTEREST_Q:.1f}m a quarter")
    ax.legend(loc="upper right")
    ax.set_xticks(xs, [f"TL weakens {s:.0%}" if s else "No shock" for s in scen.shock])
    ax.set_ylabel("Quarterly adjusted EBITDA, USD m")
    ax.set_title("A 30% lira shock breaks total finance cost cover, but cash interest stays covered")
    ax.set_ylim(0, scen.ebitda_no_pass.max() * 1.25)
    plotting.source_note(fig, f"Base: Q3'26 revenue ${R:.1f}m, adj. EBITDA ${Q3_ADJ_EBITDA}m. Assumes {USD_LINKED_COST_SHARE:.0%} of costs are USD-linked and no price increase in the shock quarter [A].")
    plotting.save(fig, OUT / "02_interest_coverage_shock.png")

    # 3. carry backtest (shared with THY, from Marti's side)
    fig, ax = plt.subplots()
    lbl = bt.start.dt.strftime("%b %y")
    xs = np.arange(len(bt))
    ax.bar(xs - 0.2, bt.fwd_premium_pct, 0.4, color=plotting.GREY, label="What the 3m forward charged (premium over spot)")
    ax.bar(xs + 0.2, bt.realised_move_pct, 0.4, color=plotting.NAVY, label="How much USD/TRY actually rose")
    ax.set_xticks(xs, lbl, rotation=45)
    ax.set_ylabel("% over 3 months")
    hit = (bt.hedge_gain > 0).mean()
    ax.set_title(f"Buying USD forward paid off in only {hit:.0%} of quarters since Dec 2023")
    ax.legend(loc="upper right")
    plotting.source_note(fig, "Rolling 3 month USD/TRY forwards priced off TCMB policy rate and Fed funds upper bound (covered interest parity). Yahoo Finance spot.")
    plotting.save(fig, OUT / "03_forward_vs_realised.png")

    # 4. hedge choices for 12 months of interest
    fig, ax = plt.subplots()
    ax.plot(end_levels, tl_unhedged / 1e3, color=plotting.ORANGE, lw=2, label="Do nothing, buy USD as payments fall due")
    ax.plot(end_levels, tl_forward / 1e3, color=plotting.GREY, lw=2, label=f"Lock in with forwards (1y fwd {fwd_1y:.1f})")
    ax.plot(end_levels, tl_tail / 1e3, color=plotting.TEAL, lw=2, label=f"Tail hedge: USD call struck at {k_otm:.1f}")
    ax.axvline(fwd_1y, color="black", ls=":", lw=0.8)
    ax.set_xlabel("USD/TRY at the end of 2027")
    ax.set_ylabel("TL needed to pay 12 months of interest, TL bn")
    ax.set_title("Forwards only win if the lira falls faster than the interest gap")
    ax.legend(loc="upper left")
    plotting.source_note(fig, f"Cash interest ${annual_interest:.1f}m a year (H1'26 interest paid x2). Option priced with Garman-Kohlhagen, vol {FX_VOL_ASSUMED:.0%} [A], TRY {r_try:.0%}, USD {r_usd:.0%}.")
    plotting.save(fig, OUT / "04_hedge_choices.png")

    summary = {
        "usdtry_spot": s0,
        "try_rate": r_try, "usd_rate": r_usd,
        "fwd_1y": fwd_1y, "fwd_premium_1y": fwd_premium,
        "breakeven_depreciation_1y": fx.breakeven_depreciation(r_try, r_usd),
        "annual_interest_usd_m": annual_interest,
        "annual_interest_try_bn_at_spot": annual_interest * s0 / 1e3,
        "cash_months_of_cash_interest": CASH / CASH_INTEREST_Q * 3,
        "cash_interest_q": CASH_INTEREST_Q,
        "tl_share_of_cash_jun26": TL_TIME_DEPOSITS_JUN26 / CASH_JUN26,
        "call_atmf_pct_of_notional": call_atmf / s0,
        "call_otm_strike": k_otm,
        "call_otm_pct_of_notional": call_otm / s0,
        "call_otm_pct_realised_vol": call_otm_realvol / s0,
        "otm_cost_usd_m": otm_cost_tl / s0,
        "buy_fwd_hit_rate": (bt.hedge_gain > 0).mean(),
        "buy_fwd_avg_quarterly_pct": bt.hedge_gain_pct.mean(),
        "buy_fwd_worst_quarter_pct": bt.hedge_gain_pct.min(),
        "buy_fwd_best_quarter_pct": bt.hedge_gain_pct.max(),
        "buy_fwd_cumulative_pct": (np.prod(1 + bt.hedge_gain_pct / 100) - 1) * 100,
        "usdtry_rise_since_start_pct": (spot.iloc[-1] / spot.iloc[0] - 1) * 100,
        "mrt_share_price": d["mrt"].dropna().iloc[-1],
        "conversion_price": CONVERSION_PRICE,
        "lt_fin_liab_usd_m": LT_FIN_LIAB,
        "rev_yoy_usd_q3": rev.yoy_usd.iloc[-1], "rev_yoy_try_q3": rev.yoy_try.iloc[-1],
    }
    pd.Series(summary).to_csv(Path(__file__).parent / "summary.csv", header=["value"])
    rev.to_csv(Path(__file__).parent / "revenue_usd_try.csv")
    scen.to_csv(Path(__file__).parent / "shock_scenarios.csv", index=False)
    bt.to_csv(Path(__file__).parent / "usdtry_rolling_buy_forward.csv", index=False)
    return summary, rev, scen, bt


if __name__ == "__main__":
    s, rev, scen, bt = run()
    pd.set_option("display.width", 160)
    print(pd.Series(s).to_string())
    print(rev.round(3).to_string())
    print(scen.round(2).to_string(index=False))
    print(bt[["fwd_premium_pct", "realised_move_pct", "hedge_gain_pct"]].round(2).to_string(index=False))
