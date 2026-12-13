"""Scoreboard, 10-year assumptions and 2027 scenarios.
Scenario numbers are Markets Lab judgement built on the analysis in a1-a5;
the arithmetic behind them is here so anyone can change the inputs."""
import json

import pandas as pd

from ..common import (BLUE, GREEN, GREY, MUTED, NAVY, ORANGE, RED, METRICS,
                      fig, metric, save, table)


def m():
    return json.loads(METRICS.read_text())


def run():
    k = m()
    # ------------------------------------------------ 2026 scoreboard
    sb = pd.Series({
        "Nikkei 225": 18.4, "S&P/TSX": 11.3, "FTSE 100": 10.5, "S&P 500": 3.2,
        "US dollar (ML index)": k["usd_idx_ytd"],
        "BIST 100 (TL)": k["bist_ytd_tl"], "Gold": (3833.26 / 4354.15 - 1) * 100,
        "Lira vs USD": k["try_vs_usd_ytd"], "BIST 100 (USD)": k["bist_ytd_usd"],
        "Bitcoin": -32.0,
        "Brent spot": (k["brent_spot_last"] / k["brent_spot_end2025"] - 1) * 100,
    }).sort_values()
    table(sb.round(1).to_frame("ytd_pct"), "scoreboard_2026")
    f, ax = fig(7.2, 3.9)
    cols = [GREEN if v > 0 else RED for v in sb.values]
    ax.barh(sb.index, sb.values, color=cols, height=0.6)
    for i, v in enumerate(sb.values):
        ax.text(v + (1.2 if v >= 0 else -1.2), i, f"{v:+.1f}%", va="center",
                ha="left" if v >= 0 else "right", fontsize=8.5, color=NAVY)
    ax.axvline(0, color=MUTED, lw=0.8)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    ax.set_xlim(-48, 80)
    ax.set_title("2026 so far: oil won, almost everything else had a rough ride")
    save(f, "g_scoreboard", "Price returns, local currency unless noted, latest available close (7 to 11 Dec 2026). Sources in appendix")

    # ------------------------------------------------ 10-year assumptions
    infl = 2.5
    eq_real = k["cape_fwd_pred_real"]
    ust = k["us10y_last_monthly"]
    rows = [
        ["US large-cap equities", eq_real + infl, f"CAPE regression ({k['cape_now']:.1f}) gives {eq_real:.1f}% real + {infl}% inflation"],
        ["US 10y Treasury", ust, "Starting yield; historically explains most of 10y bond returns"],
        ["US cash", 3.75, "Average of SEP path 2027 to 2029 plus long-run 3.4%"],
        ["60/40 US", 0.6 * (eq_real + infl) + 0.4 * ust, "Weighted, no rebalancing bonus"],
        ["Gold", 3.0, "0.5% real (below its 1971-2025 average) with the real price still ~1.3x the 1980 top"],
    ]
    lt = pd.DataFrame(rows, columns=["Asset", "Expected return % p.a. (USD, nominal)", "How we got there"]).set_index("Asset")
    lt.iloc[:, 0] = lt.iloc[:, 0].round(1)
    table(lt, "ten_year_assumptions")

    # ------------------------------------------------ Turkey 2027 scenario arithmetic
    spot = k["usdtry_last"]
    rows = []
    for name, p, cpi, real_app, pol in [("Base: slow grind", 0.55, 23.0, 4.0, 30.0),
                                         ("Bull: peace + credibility", 0.20, 19.0, 6.0, 26.0),
                                         ("Bear: second shock", 0.25, 32.0, -6.0, 42.0)]:
        dep = (1 + cpi / 100) / (1 + real_app / 100) - 1
        rows.append([name, p, cpi, pol, round(spot * (1 + dep), 1), round(dep * 100, 1)])
    ts = pd.DataFrame(rows, columns=["Scenario", "Prob.", "CPI end-2027 %", "Policy rate end-2027 %",
                                     "USD/TRY end-2027", "Lira depreciation %"]).set_index("Scenario")
    table(ts, "turkey_scenarios_2027")
    exp_fx = (ts["Prob."] * ts["USD/TRY end-2027"]).sum()
    metric("tr_exp_usdtry_2027", float(exp_fx))
    metric("tr_exp_cpi_2027", float((ts["Prob."] * ts["CPI end-2027 %"]).sum()))

    gs = pd.DataFrame([
        ["Base: sticky, then slower", 0.50, "4.50-4.75%", "4.6-5.0%", "$75-90", "$3,600-4,200", "7,200-7,800"],
        ["Bull: Hormuz reopens, AI earns its keep", 0.20, "4.00-4.25%", "4.0-4.4%", "$60-70", "$3,300-3,800", "8,000-8,600"],
        ["Bear: stagflation + capex cut", 0.30, "4.75-5.25%", "5.2-5.8%", "$110+", "$4,300-5,000", "5,800-6,500"],
    ], columns=["Scenario", "Prob.", "Fed funds end-27", "US 10y", "Brent", "Gold", "S&P 500"]).set_index("Scenario")
    table(gs, "global_scenarios_2027")
