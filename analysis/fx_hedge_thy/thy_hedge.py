"""Turkish Airlines: fuel and FX hedge proposal for 2027.

What this script does, step by step
1. Loads jet fuel (US Gulf Coast, FRED) and EUR/USD, USD/TRY (Yahoo) from the data snapshot.
2. Rebuilds THY's currency mix from the 3Q26 investor presentation and turns it into
   net exposures in USD, using a simple 9M26 run-rate.
3. Turns the jet fuel index into an "index tonnes" volume so the 2027 bill can be simulated.
4. Simulates 20,000 paths for the 2027 average fuel price and compares four strategies:
   unhedged, current 12% swaps, a 50% layered programme (swaps + zero cost collar), and caps.
5. Looks at the EUR/USD leg and at what rolling USD/TRY forwards would have done since 2024.
6. Saves charts to ./charts and the key numbers to ./summary.csv.

Every input is tagged [S] sourced or [A] assumed. Assumptions are listed in README.md.
Run from the repo root:  python analysis/fx_hedge_thy/thy_hedge.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from marketslab import fx, options, plotting, risk  # noqa: E402
from marketslab.data import daily_policy_rates, load_market_data  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "charts"
plotting.setup()

GAL_PER_TONNE = 330.0  # [A] about 1,250 litres of jet fuel per metric tonne

# ---------------------------------------------------------------- inputs
REV_9M26 = 21.420         # [S] bn USD, 3Q26 investor presentation
FUEL_9M26 = 6.929         # [S] bn USD
EBIT_9M26 = 1.124         # [S] bn USD
FUEL_2025 = 6.07          # [S] bn USD, FY25 results
HEDGE_2026 = 0.50         # [S] share of 2026 fuel hedged
HEDGE_2027 = 0.12         # [S] share of 2027 fuel hedged at 3Q26
ASK_GROWTH_2027 = 0.055   # [S] guidance 5-6%, midpoint
FUEL_EFFICIENCY = 0.01    # [A] fuel burn per ASK improves 1% a year with new aircraft
PLAN_LOW, PLAN_HIGH = 1000, 1200  # [S] THY 2027 planning scenarios, USD per tonne

REV_MIX = {"USD": 36.6, "USD correlated": 16.1, "EUR": 26.4, "EUR correlated": 10.7,
           "JPY": 8.1, "TRY and other": 2.1}            # [S] 3Q26, % of revenue
COST_MIX = {"USD": 53.4, "USD correlated": 0.0, "EUR": 9.4, "EUR correlated": 0.0,
            "JPY": 0.0, "TRY and other": 37.2}          # [S] TRY 33.9 + other 3.3

R_USD = 0.04              # [A] USD rate for discounting
VOL_ASSUMED = 0.45        # [A] 2027 jet fuel vol: between calm 2024-25 (~31%) and 2026 (~62%)
EUR_RATE = 0.02           # [A] EUR money market rate


def run():
    d = load_market_data()
    jet = d["jet_fuel"].dropna()
    jet_t = jet * GAL_PER_TONNE

    # ---------------------------------------------------- step 2: currency exposure
    rev_rr = REV_9M26 / 0.75
    cost_rr = (REV_9M26 - EBIT_9M26) / 0.75
    mix = pd.DataFrame({"revenue": REV_MIX, "cost": COST_MIX})
    mix["revenue_bn"] = mix.revenue / 100 * rev_rr
    mix["cost_bn"] = mix.cost / 100 * cost_rr
    mix["net_bn"] = mix.revenue_bn - mix.cost_bn

    # ---------------------------------------------------- step 3: fuel volume
    index_tonnes_2025 = FUEL_2025 * 1e9 / (jet["2025"].mean() * GAL_PER_TONNE)
    tonnes_2027 = index_tonnes_2025 * (1 + 0.04) * (1 + ASK_GROWTH_2027 - FUEL_EFFICIENCY)
    # 2026 capacity growth was cut to low single digits, 4% is our guess [A]

    spot_t = jet_t.iloc[-1]
    realised_vol = np.log(jet).diff().dropna()[-252:].std() * np.sqrt(252)
    vol = VOL_ASSUMED

    # ---------------------------------------------------- step 4: simulation
    # monthly prices for Jan to Dec 2027 (steps 1..12 after end of Dec 2026),
    # flat forward at today's level [A]
    paths = risk.simulate_gbm(spot_t, 0.0, vol, T=13 / 12, steps=13, n_paths=20_000)
    avg_2027 = paths[:, 1:13].mean(axis=1)

    T = 7 / 12  # options priced at the average 2027 fixing date, a simplification [A]
    cap_k = 1300.0
    collar_put = options.collar_strikes_zero_cost(spot_t, T, R_USD, vol, cap_k)
    cap_premium = options.black76(spot_t, cap_k, T, R_USD, vol, "call")

    def effective_price(p, swap=0.0, collar=0.0, caps=0.0):
        """Average price paid per tonne after hedges, for market price p."""
        unhedged = 1 - swap - collar - caps
        collar_leg = np.clip(p, collar_put, cap_k)
        caps_leg = np.minimum(p, cap_k) + cap_premium * np.exp(R_USD * T)
        return unhedged * p + swap * spot_t + collar * collar_leg + caps * caps_leg

    strategies = {
        "Unhedged": dict(),
        "Current (12% swaps)": dict(swap=HEDGE_2027),
        "Proposal: 30% swaps + 20% collar": dict(swap=0.30, collar=0.20),
        "50% caps at 1,300": dict(caps=0.50),
    }
    rows = []
    bills = {}
    for name, s in strategies.items():
        bill = effective_price(avg_2027, **s) * tonnes_2027 / 1e9
        bills[name] = bill
        rows.append(dict(strategy=name, mean_bn=bill.mean(), p50_bn=np.median(bill),
                         p95_bn=np.quantile(bill, 0.95), p05_bn=np.quantile(bill, 0.05),
                         cost_at_risk_bn=np.quantile(bill, 0.95) - np.median(bill)))
    strat = pd.DataFrame(rows)

    # sensitivity: same proposal if 2027 is as wild as 2026 (realised vol)
    paths_hi = risk.simulate_gbm(spot_t, 0.0, realised_vol, T=13 / 12, steps=13, n_paths=20_000)
    avg_hi = paths_hi[:, 1:13].mean(axis=1)
    p95_hi_unhedged = np.quantile(avg_hi * tonnes_2027 / 1e9, 0.95)
    p95_hi_proposal = np.quantile(effective_price(avg_hi, swap=0.30, collar=0.20) * tonnes_2027 / 1e9, 0.95)

    # ---------------------------------------------------- step 5: EUR/USD and USD/TRY
    eurusd = d["eurusd"].dropna()
    eur_bloc_net = mix.loc[["EUR", "EUR correlated"], "net_bn"].sum()
    eur_move = eurusd.iloc[-1] / eurusd["2025-12"].iloc[-1] - 1
    eur_impact = eur_bloc_net * eur_move
    eur_fwd_1y = fx.forward_rate(eurusd.iloc[-1], R_USD, EUR_RATE, 1.0)

    rates = daily_policy_rates(d.index)
    spot = d["usdtry"].dropna()
    rates = rates.reindex(spot.index)
    bt_sell = fx.rolling_forward_hedge(spot, rates["TCMB"], rates["FED"], 91, side="sell")
    try_net_short = -mix.loc["TRY and other", "net_bn"]

    # ---------------------------------------------------- charts
    # 1. fuel price with planning scenarios
    fig, ax = plt.subplots()
    ax.plot(jet_t.index, jet_t, color=plotting.NAVY, lw=1.4, label="US Gulf Coast jet fuel")
    for lvl, lab in [(PLAN_LOW, "THY 2027 plan, low case"), (PLAN_HIGH, "THY 2027 plan, high case")]:
        ax.axhline(lvl, ls="--", lw=1, color=plotting.ORANGE)
        ax.text(jet_t.index[5], lvl + 25, f"{lab}: ${lvl:,}/t", color=plotting.ORANGE, fontsize=9)
    ax.axvspan(pd.Timestamp("2026-03-01"), jet_t.index[-1], color=plotting.GREY, alpha=0.10)
    ax.text(pd.Timestamp("2026-02-20"), jet_t.max() * 0.98, "Middle East conflict \u2192", fontsize=9, color=plotting.GREY, va="top", ha="right")
    ax.set_title("Jet fuel averaged about $700/t in 2025, then peaked above $1,500/t in 2026")
    ax.set_ylabel("USD per metric tonne")
    ax.legend(loc="upper left", bbox_to_anchor=(0, 0.88))
    plotting.source_note(fig, "Source: FRED (DJFUELUSGULF), THY 3Q26 earnings call. 1 tonne taken as 330 gallons.")
    plotting.save(fig, OUT / "01_jet_fuel_price.png")

    # 2. currency mismatch
    fig, ax = plt.subplots()
    cats = list(REV_MIX)
    x = np.arange(len(cats))
    ax.bar(x - 0.2, mix.revenue, 0.4, color=plotting.NAVY, label="Share of revenue")
    ax.bar(x + 0.2, mix.cost, 0.4, color=plotting.ORANGE, label="Share of costs")
    for i, c in enumerate(cats):
        ax.text(i - 0.2, mix.revenue[c] + 0.8, f"{mix.revenue[c]:.0f}%", ha="center", fontsize=9)
        ax.text(i + 0.2, mix.cost[c] + 0.8, f"{mix.cost[c]:.0f}%", ha="center", fontsize=9)
    ax.set_xticks(x, [c.replace(" ", "\n", 1) for c in cats])
    ax.set_ylabel("% of total")
    ax.set_title("THY earns in EUR and USD but pays a third of its costs in lira")
    ax.legend()
    plotting.source_note(fig, "Source: THY 3Q26 investor presentation. 'TRY and other' cost includes 3.3% other currencies.")
    plotting.save(fig, OUT / "02_currency_mix.png")

    # 3. payoff of each strategy
    p = np.linspace(600, 2000, 300)
    fig, ax = plt.subplots()
    colors = [plotting.GREY, plotting.TEAL, plotting.NAVY, plotting.ORANGE]
    for (name, s), col in zip(strategies.items(), colors):
        ax.plot(p, effective_price(p, **s), lw=2 if "Proposal" in name else 1.4, color=col, label=name)
    ax.axvline(spot_t, color="black", lw=0.8, ls=":")
    ax.text(spot_t + 10, 650, f"today ${spot_t:,.0f}/t", fontsize=9)
    ax.set_xlabel("2027 average market price, USD/t")
    ax.set_ylabel("Price THY actually pays, USD/t")
    ax.set_title("What each hedge does to the price THY pays")
    ax.legend(loc="upper left")
    plotting.source_note(fig, f"Collar: buy cap at $1,300/t, sell floor at ${collar_put:,.0f}/t (zero cost, Black-76, vol {vol:.0%}). Swaps struck at today's price.")
    plotting.save(fig, OUT / "03_hedge_payoffs.png")

    # 4. distribution of the 2027 bill
    fig, ax = plt.subplots()
    data = [bills[k] for k in strategies]
    bp = ax.boxplot(data, orientation="horizontal", whis=(5, 95), showfliers=False, patch_artist=True,
                    tick_labels=list(strategies))
    for patch, col in zip(bp["boxes"], colors):
        patch.set_facecolor(col)
        patch.set_alpha(0.55)
    for i, b in enumerate(data, start=1):
        ax.text(np.quantile(b, 0.95) + 0.1, i, f"95th pct ${np.quantile(b, 0.95):.1f}bn", va="center", fontsize=9)
    ax.set_xlabel("Simulated 2027 fuel bill, USD bn (box = 25th to 75th pct, whiskers = 5th to 95th)")
    ax.set_title("The proposal cuts the bad-case fuel bill without paying a premium")
    ax.set_xlim(left=max(0, min(np.quantile(b, 0.04) for b in data) - 0.5),
                right=max(np.quantile(b, 0.95) for b in data) + 2.2)
    plotting.source_note(fig, f"20,000 simulated paths, lognormal, vol {vol:.0%} (assumed), flat forward. Volume {tonnes_2027/1e6:.1f}m index tonnes.")
    plotting.save(fig, OUT / "04_fuel_bill_2027.png")

    # 5. EUR/USD
    fig, ax = plt.subplots()
    ax.plot(eurusd.index, eurusd, color=plotting.NAVY, lw=1.4)
    ax.axhline(eurusd["2025-12"].iloc[-1], color=plotting.GREY, ls="--", lw=1)
    ax.set_title(f"EUR/USD is down {abs(eur_move):.1%} since the end of 2025")
    ax.set_ylabel("USD per EUR")
    ax.text(eurusd.index[15], eurusd.max() * 0.995,
            f"THY's net EUR inflow is about ${eur_bloc_net:.1f}bn a year,\nso this move costs roughly ${abs(eur_impact)*1000:,.0f}m a year in USD terms",
            fontsize=9.5, va="top")
    plotting.source_note(fig, "Source: Yahoo Finance (EURUSD=X), THY 3Q26 currency mix, own calculation.")
    plotting.save(fig, OUT / "05_eurusd.png")

    # summary numbers
    summary = {
        "revenue_run_rate_bn": rev_rr,
        "cost_run_rate_bn": cost_rr,
        "net_eur_bloc_bn": eur_bloc_net,
        "net_usd_bloc_bn": mix.loc[["USD", "USD correlated"], "net_bn"].sum(),
        "net_try_short_bn": try_net_short,
        "eurusd_move_since_dec25": eur_move,
        "eur_impact_bn": eur_impact,
        "eurusd_spot": eurusd.iloc[-1],
        "eurusd_fwd_1y": eur_fwd_1y,
        "jet_spot_usd_t": spot_t,
        "jet_vol_realised_1y": realised_vol,
        "jet_vol_assumed": vol,
        "p95_unhedged_if_vol_realised_bn": p95_hi_unhedged,
        "p95_proposal_if_vol_realised_bn": p95_hi_proposal,
        "jet_peak_usd_t": jet_t.max(),
        "jet_peak_date": str(jet_t.idxmax().date()),
        "jet_2025_avg_usd_t": jet["2025"].mean() * GAL_PER_TONNE,
        "index_tonnes_2027_m": tonnes_2027 / 1e6,
        "collar_put_strike": collar_put,
        "cap_strike": cap_k,
        "cap_premium_usd_t": cap_premium,
        "bill_per_100_usd_t_bn": tonnes_2027 * 100 / 1e9,
        "usdtry_sell_fwd_hit_rate": (bt_sell.hedge_gain > 0).mean(),
        "usdtry_sell_fwd_avg_gain_pct": (bt_sell.hedge_gain / bt_sell.spot_start).mean() * 100,
    }
    pd.Series(summary).to_csv(Path(__file__).parent / "summary.csv", header=["value"])
    strat.to_csv(Path(__file__).parent / "strategies.csv", index=False)
    mix.to_csv(Path(__file__).parent / "currency_mix.csv")
    bt_sell.to_csv(Path(__file__).parent / "usdtry_rolling_sell_forward.csv", index=False)
    return summary, strat, mix


if __name__ == "__main__":
    s, strat, mix = run()
    pd.set_option("display.width", 160)
    print(pd.Series(s).to_string())
    print(strat.round(2).to_string(index=False))
    print(mix.round(2).to_string())
