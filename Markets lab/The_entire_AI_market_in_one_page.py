"""
AI market stress-test: numerical analysis + charts (one PNG per chart).

Run:  python3 ai_market_analysis.py            -> writes ./charts/*.png and prints key numbers
Edit the CONFIG block to change assumptions; every projection re-computes.

DATA PROVENANCE
  [S]  = sourced from a published figure (source named in the comment)
  [A]  = my assumption / rough approximation - change it and re-run
  [I]  = interpolated between sourced anchors (display only)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ CONFIG
# Big-4 hyperscaler capex, $B (Microsoft, Alphabet, Amazon, Meta)
CAPEX_HIST = {2022: 150, 2023: 145, 2024: 240,          # [A] rough, from company filings; verify
              2025: 410, 2026: 725,                      # [S] FT/Yahoo tally: $410B -> ~$725B
              2027: 1000}                                # [S] Moody's/Evercore/BofA: close to / above $1T
BASELINE_CAPEX = 145        # [A] pre-AI "normal cloud" capex; only the excess is AI-incremental
CAPEX_GROWTH = {            # [A] scenario growth after 2027 (negative = retrenchment)
    "bull": [0.25, 0.15, 0.10, 0.08, 0.06],
    "base": [0.10, 0.05, 0.00, -0.05, 0.00],
    "bear": [-0.20, -0.20, -0.10, 0.00, 0.00],
}
REV_2026 = 130              # [A] end-user AI revenue 2026, $B (OpenAI ~36 forecast, MSFT AI run-rate 37, AWS >15, others)
REV_GROWTH = {              # [A] yearly growth 2027-2032
    "bull": [0.80, 0.70, 0.60, 0.50, 0.40, 0.30],
    "base": [0.55, 0.42, 0.33, 0.27, 0.22, 0.18],
    "bear": [0.30, 0.22, 0.16, 0.12, 0.10, 0.08],
}
SHORT_LIFE, LONG_LIFE, SHORT_SHARE = 5, 20, 0.70   # [S] ~70% of DC spend is GPUs/servers, 4-6y life
WACC = 0.09                 # [A] 10Y ~5.0% (Nov 2026) + ~4% equity risk premium
MARGIN = 0.45               # [A] cash margin on AI revenue before capital charges
GDP_2026, GDP_G = 31_500, 0.045                     # [A] US nominal GDP $B and growth

# ------------------------------------------------------------------ STYLE
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e6e5e1"
BLUE, ORANGE, AQUA, VIOLET, RED = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6", "#e34948"
plt.rcParams.update({
    "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 10.5,
    "axes.titlesize": 13, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "lines.linewidth": 2.0,
})


def finish(fig, ax, name, title, sub=None, src=None):
    esc = lambda t: t.replace("$", r"\$")          # avoid matplotlib treating $...$ as math
    ax.set_axisbelow(True)
    fig.text(0.012, 0.975, esc(title), fontsize=13, fontweight="bold", va="top", ha="left")
    if sub:
        fig.text(0.012, 0.922, esc(sub), fontsize=9.5, color=INK2, va="top", ha="left")
    if src:
        fig.text(0.012, 0.006, esc(src), fontsize=7.5, color=INK2, va="bottom", ha="left")
    fig.tight_layout(rect=(0, 0.035 if src else 0, 1, 0.885))
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)
    print("saved", name)


def crf(r, n):
    return r / (1 - (1 + r) ** -n)


def path(growth, start_year=2027):
    c = dict(CAPEX_HIST)
    for i, g in enumerate(growth):
        c[start_year + 1 + i] = c[start_year + i] * (1 + g)
    return c


def required_revenue(capex, wacc=WACC, margin=MARGIN):
    """Annual end-user revenue needed so AI-incremental capex earns its cost of capital."""
    inc = {y: max(v - BASELINE_CAPEX, 0) for y, v in capex.items()}
    years = sorted(capex)
    out = {}
    for t in years:
        charge = 0.0
        for s, x in inc.items():
            if s <= t < s + SHORT_LIFE:
                charge += SHORT_SHARE * x * crf(wacc, SHORT_LIFE)
            if s <= t < s + LONG_LIFE:
                charge += (1 - SHORT_SHARE) * x * crf(wacc, LONG_LIFE)
        out[t] = charge / margin
    return out


def revenue_path(growth):
    r = {2026: REV_2026}
    for i, g in enumerate(growth):
        r[2027 + i] = r[2026 + i] * (1 + g)
    return r


# ------------------------------------------------------------------ 1. AI vs telecom, % of GDP
def chart_telecom_vs_ai():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    # t = years since buildout start. Telecom start 1996, AI start 2023.
    tel_t, tel = [0, 4], [0.8, 1.2]                              # [S] Apollo: +0.4pp late-90s, peak 1.2% in 2000
    ai_t = [0, 2, 4, 6]; ai = [0.6, 1.4, 3.1, 3.0]               # [S] Apollo: 0.6% (2023), 1.4% (2025), 3.1% (2027), ~3% 2027-29
    ax.plot(tel_t, tel, color=ORANGE, marker="o", ms=8, mfc=SURF, mew=2)
    ax.plot(ai_t, ai, color=BLUE, marker="o", ms=8, mfc=SURF, mew=2)
    ax.axhline(6.6, color=INK2, lw=1, ls=(0, (4, 3)))
    ax.text(6.05, 6.72, "US housing boom peak: 6.6% of GDP (2005)", ha="right", fontsize=9, color=INK2)
    ax.annotate("Telecom/fiber peak 1.2% (2000),\nthen the bust", (4, 1.2), (4.55, 0.35),
                color=INK, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=ORANGE))
    ax.text(0.1, 0.3, "Telecom 1996 start: 0.8%", color=ORANGE, fontsize=9.5, fontweight="bold")
    ax.text(0.15, 2.3, "AI data-center capex\n(consensus path)", color=BLUE, fontsize=9.5, fontweight="bold")
    ax.text(4.05, 3.45, "3.1% in 2027  (2.6x the telecom peak)", color=BLUE, fontsize=9.5)
    ax.set_xlabel("Years since buildout began  (telecom: 1996 = 0 | AI: 2023 = 0)")
    ax.set_ylabel("Capex, % of US GDP")
    ax.set_ylim(0, 7.5); ax.set_xlim(-0.1, 6.2)
    finish(fig, ax, "01_capex_vs_telecom_boom.png",
           "AI capex is already ~2.6x the telecom bubble's peak, as a share of GDP",
           "Anchors only; no interpolation drawn between them",
           "Sources: Apollo (T. Slok, Aug 2026) for GDP shares; Quartz/Moody's for telecom peak 1.0-1.2%.")


# ------------------------------------------------------------------ 2. Index concentration
def chart_concentration():
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    yrs = [1992.5, 2000, 2015, 2025, 2026.55, 2026.9]
    w = [18.5, 23.0, 19.0, 40.7, 43.0, 39.0]    # [S] RBC (1990-95 ~18-19, YE2000 ~23, 2015 ~19, 2025 40.7), 24/7 WallSt (Jul'26 43), Motley Fool (Nov'26 ~39)
    ax.plot(yrs, w, color=BLUE, marker="o", ms=8, mfc=SURF, mew=2, lw=0)
    ey, ev = [2015, 2025, 2026.55], [19, 32, 30]   # [S] RBC (2015: ~19, 2025: ~32), 24/7 Wall St (~30)
    ax.plot(ey, ev, color=ORANGE, marker="o", ms=8, mfc=SURF, mew=2, lw=0)
    ax.annotate("Dot-com: peak 27% intra-2000", (2000, 23), (1993, 29), fontsize=9.5,
                arrowprops=dict(arrowstyle="-", color=INK2))
    ax.annotate("Jul 2026: 43%", (2026.55, 43), (2017.5, 45), fontsize=9.5,
                arrowprops=dict(arrowstyle="-", color=INK2))
    ax.annotate("Nov 2026 sell-off: ~39%", (2026.9, 39), (2016.5, 41), fontsize=9.5,
                arrowprops=dict(arrowstyle="-", color=INK2))
    ax.text(2005, 38.8, "Top-10 share of S&P 500 market cap", color=BLUE, fontweight="bold", fontsize=10)
    ax.text(2006.5, 26.8, "Top-10 share of S&P 500 earnings", color=ORANGE, fontweight="bold", fontsize=10)
    ax.annotate("", (2025, 32), (2025, 40.7), arrowprops=dict(arrowstyle="<->", color=INK2))
    ax.text(2025.3, 35.5, "valuation\ngap ~9pp", ha="left", fontsize=9, color=INK2)
    ax.set_ylim(10, 48); ax.set_xlim(1990, 2028.5)
    ax.set_ylabel("% of index")
    finish(fig, ax, "02_index_concentration.png",
           "Top-10 weight is ~2x its 2015 level, while earnings share rose far less",
           "Unevenly spaced anchor points from different sources - not a continuous time series",
           "Sources: RBC Wealth Mgmt (Jan 2026), 24/7 Wall St (Jul 2026), Motley Fool (Nov 2026), Barclays via AOL.")


# ------------------------------------------------------------------ 3. Capex regression
def chart_regression():
    yrs = np.array(sorted(CAPEX_HIST)); cap = np.array([CAPEX_HIST[y] for y in yrs], float)
    b, a = np.polyfit(yrs, np.log(cap), 1)
    pred = np.exp(a + b * yrs)
    r2 = 1 - np.sum((np.log(cap) - (a + b * yrs)) ** 2) / np.sum((np.log(cap) - np.log(cap).mean()) ** 2)
    cagr = np.exp(b) - 1
    fy = np.arange(2022, 2031)
    fit = np.exp(a + b * fy)
    gdp = GDP_2026 * (1 + GDP_G) ** (fy - 2026)
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    ax.plot(fy, fit, color=BLUE, lw=2, ls=(0, (5, 3)))
    ax.plot(yrs, cap, color=BLUE, marker="o", ms=8, mfc=SURF, mew=2, lw=0)
    ax.plot(fy, 0.03 * gdp, color=ORANGE, lw=1.6)
    ax.plot(fy, 0.05 * gdp, color=RED, lw=1.6)
    ax.text(2030.08, 0.03 * gdp[-1], "3% of GDP", color=ORANGE, va="center", fontsize=9.5, fontweight="bold")
    ax.text(2030.08, 0.05 * gdp[-1], "5% of GDP", color=RED, va="center", fontsize=9.5, fontweight="bold")
    ax.text(2030.08, fit[-1], f"trend: ${fit[-1]/1000:.1f}T", color=BLUE, va="center", fontsize=9.5, fontweight="bold")
    ax.text(2022, 1900, f"OLS on ln(capex), 2022-27:  CAGR {cagr:.0%},  R² = {r2:.2f}\n"
                        f"Extrapolated 2030 capex = {fit[-1]/gdp[-1]:.1%} of US GDP", fontsize=10, color=INK)
    ax.set_xlim(2021.7, 2031.6); ax.set_ylabel("Big-4 hyperscaler capex, $B")
    ax.set_xticks(range(2022, 2031))
    finish(fig, ax, "03_capex_regression.png",
           "A clean exponential fit that cannot continue: trend implies ~9% of GDP by 2030",
           "Dots = data (2022-24 approx., 2025-27 guidance/consensus); dashed = log-linear trend",
           "Sources: FT/Yahoo Finance tally (2025, 2026), Moody's/Evercore/BofA (2027). 2022-24 approximate. GDP growth assumed 4.5%.")
    print(f"[regression] CAGR={cagr:.1%} R2={r2:.3f} 2030 trend=${fit[-1]:,.0f}B = {fit[-1]/gdp[-1]:.1%} of GDP")


# ------------------------------------------------------------------ 4. Required revenue heatmap
def chart_heatmap():
    capital = 3000   # $B cumulative AI-incremental capex (roughly big-4 2024-27 plus other builders) [A]
    lives = [3, 4, 5, 6, 8, 10]
    waccs = [0.07, 0.08, 0.09, 0.10, 0.11, 0.12, 0.13]
    z = np.array([[capital * crf(r, n) / MARGIN / 1000 for n in lives] for r in waccs])
    cmap = LinearSegmentedColormap.from_list("b", ["#e8f0fb", "#2a78d6", "#0e2f63"])
    fig, ax = plt.subplots(figsize=(8.8, 5.6))
    ax.grid(False)
    im = ax.imshow(z, cmap=cmap, aspect="auto", vmin=0.9, vmax=3.4)
    for i in range(len(waccs)):
        for j in range(len(lives)):
            ax.text(j, i, f"${z[i, j]:.1f}T", ha="center", va="center", fontsize=10,
                    color="white" if z[i, j] > 1.9 else INK)
    ax.set_xticks(range(len(lives))); ax.set_xticklabels([f"{n} yrs" for n in lives])
    ax.set_yticks(range(len(waccs))); ax.set_yticklabels([f"{r:.0%}" for r in waccs])
    ax.set_xlabel("Useful life of the hardware"); ax.set_ylabel("Cost of capital (WACC)")
    for s in ax.spines.values():
        s.set_visible(False)
    finish(fig, ax, "04_required_revenue_heatmap.png",
           "Annual AI revenue needed to earn the cost of capital on $3T of capex",
           f"Cash margin {MARGIN:.0%} on revenue; capital recovery factor. Apollo/UBS say $1.5-2T by 2028-30.",
           "Method: required revenue = capex x CRF(WACC, life) / margin. Capex base and margin are assumptions.")
    print("[heatmap] 5y life, 9% WACC ->", f"${z[waccs.index(0.09), lives.index(5)]:.2f}T")


# ------------------------------------------------------------------ 5. Scenarios: revenue vs required
def chart_scenarios():
    req = {k: required_revenue(path(g)) for k, g in CAPEX_GROWTH.items()}
    rev = {k: revenue_path(g) for k, g in REV_GROWTH.items()}
    yrs = list(range(2026, 2033))
    fig, ax = plt.subplots(figsize=(9.8, 5.6))
    ax.plot(yrs, [req["base"][y] for y in yrs], color=RED, lw=2.4)
    ax.plot(yrs, [req["bear"][y] for y in yrs], color=RED, lw=1.4, ls=(0, (4, 3)))
    for k, c in (("bull", AQUA), ("base", BLUE), ("bear", ORANGE)):
        ax.plot(yrs, [rev[k][y] for y in yrs], color=c, marker="o", ms=6, mfc=SURF, mew=1.8)
        ax.text(2032.1, rev[k][2032], f"Revenue, {k}\n${rev[k][2032]:,.0f}B", color=c, fontsize=9.5,
                fontweight="bold", va="center")
    ax.text(2032.1, req["base"][2032], f"Required (base capex)\n${req['base'][2032]:,.0f}B", color=RED,
            fontsize=9.5, fontweight="bold", va="center")
    ax.text(2032.1, req["bear"][2032] - 40, f"Required\n(capex cut)\n${req['bear'][2032]:,.0f}B", color=RED,
            fontsize=9, va="top")
    ax.set_xlim(2025.8, 2034.2); ax.set_ylim(0, 2900); ax.set_ylabel("$B per year")
    finish(fig, ax, "05_revenue_vs_required_scenarios.png",
           "Required revenue outruns even the bull case through 2032 (on these assumptions)",
           f"AI-incremental big-4 capex vs assumed end-user AI revenue (2026 = ${REV_2026}B). All paths are assumptions.",
           "Required revenue = sum of annuity capital charges on each capex vintage / margin. A capex cut does not erase past charges.")
    print("[scenarios] year: required(base) | revenue bull/base/bear")
    for y in yrs:
        print(f"   {y}: {req['base'][y]:7.0f} | {rev['bull'][y]:6.0f} {rev['base'][y]:6.0f} {rev['bear'][y]:6.0f}")
    gap = {k: [rev[k][y] - req["base"][y] for y in yrs] for k in rev}
    for k in gap:
        crossing = next((y for y, g in zip(yrs, gap[k]) if g >= 0), None)
        print(f"   {k}: first year revenue >= required (base capex): {crossing}")


# ------------------------------------------------------------------ 6. Depreciation wall
def chart_depreciation():
    c = path(CAPEX_GROWTH["base"])
    yrs = list(range(2024, 2033))
    inc = {y: max(c[y] - BASELINE_CAPEX, 0) for y in c}
    def da(life_short):
        out = []
        for t in yrs:
            d = 0
            for s, x in inc.items():
                if s <= t < s + life_short:
                    d += SHORT_SHARE * x / life_short
                if s <= t < s + LONG_LIFE:
                    d += (1 - SHORT_SHARE) * x / LONG_LIFE
            out.append(d)
        return out
    a_gpu, a_fiber = da(SHORT_LIFE), da(20)
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    ax.plot(yrs, a_gpu, color=RED, marker="o", ms=6, mfc=SURF, mew=1.8)
    ax.plot(yrs, a_fiber, color=BLUE, marker="o", ms=6, mfc=SURF, mew=1.8)
    ax.text(2032.1, a_gpu[-1], f"70% of spend on 5-yr GPUs\n${a_gpu[-1]:,.0f}B/yr", color=RED, fontweight="bold", fontsize=9.5, va="center")
    ax.text(2032.1, a_fiber[-1], f"Fiber-style 20-yr life\n${a_fiber[-1]:,.0f}B/yr", color=BLUE, fontweight="bold", fontsize=9.5, va="center")
    ax.set_xlim(2023.8, 2035); ax.set_ylabel("Annual depreciation, $B")
    finish(fig, ax, "06_depreciation_wall.png",
           "Same dollars, very different burden: short-lived chips make the bill arrive early",
           "Base-case capex path; straight-line depreciation; ~70% of data-center spend assumed short-lived",
           "Compares the AI hardware mix with the telecom fiber precedent (20-30 year useful life).")
    print(f"[depreciation] 2030 D&A: GPU-mix ${a_gpu[yrs.index(2030)]:.0f}B vs long-life ${a_fiber[yrs.index(2030)]:.0f}B")


# ------------------------------------------------------------------ 7. Nvidia financing loop
def chart_nvidia():
    items = [("Credit guarantees / backstops", 118, RED),
             ("Equity stakes in customers/partners (value)", 65.5, BLUE),
             ("Buybacks, first 9 months FY27", 61.2, "#9a9a95"),
             ("Cash put into stakes, first 9 months FY27", 58.1, BLUE),
             ("   of which guarantee for OpenAI's Ohio campus", 105, RED)]
    items = [items[0], items[4], items[1], items[3], items[2]]
    fig, ax = plt.subplots(figsize=(10, 4.9))
    ax.grid(axis="y", visible=False)
    for i, (lab, v, c) in enumerate(items):
        ax.barh(i, v, color=c, height=0.55)
        ax.text(v + 2, i, f"${v:g}B", va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(items))); ax.set_yticklabels([x[0] for x in items]); ax.invert_yaxis()
    ax.set_xlim(0, 140); ax.set_xlabel("$B")
    finish(fig, ax, "07_nvidia_circular_financing.png",
           "Nvidia is both the supplier and a funder of its own demand",
           "Q3 FY27 quarterly revenue was $115.8B; stakes and guarantees add a second exposure if spending slows",
           "Sources: Nvidia 10-Q/earnings (Nov 2026) via Fortune, TechCrunch, The Next Web. Categories overlap, not additive.")


# ------------------------------------------------------------------ 8. OpenAI obligations vs revenue
def chart_openai():
    items = [("2026 revenue forecast", 36, BLUE),
             ("Average yearly compute commitment\n($1.4T over 8 years)", 175, RED),
             ("2030 revenue forecast", 350, BLUE)]
    fig, ax = plt.subplots(figsize=(9.3, 4.6))
    ax.grid(axis="y", visible=False)
    for i, (lab, v, c) in enumerate(items):
        ax.barh(i, v, color=c, height=0.5)
        ax.text(v + 5, i, f"${v}B / yr", va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(3)); ax.set_yticklabels([x[0] for x in items]); ax.invert_yaxis()
    ax.set_xlim(0, 430); ax.set_xlabel("$B per year")
    finish(fig, ax, "08_openai_commitments_vs_revenue.png",
           "Commitments run ~5x revenue today; the plan assumes ~10x revenue growth by 2030",
           "FT-reported plan: ~$278B negative free cash flow 2026-30; March round of $122B expected to run out by 2028",
           "Sources: Sam Altman post (Nov 2025) for $1.4T; FT via Crowdfund Insider/TechRepublic (Sep 2026). Yearly average is my arithmetic.")


# ------------------------------------------------------------------ 9. Venture concentration
def chart_venture():
    items = [("Global VC, Q3 2025", 50, BLUE), ("Global VC, Q3 2026", 64, BLUE),
             ("US VC, Jan-Sep 2026", 82.7, RED)]
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ax.grid(axis="x", visible=False)
    for i, (lab, v, c) in enumerate(items):
        ax.bar(i, v, color=c, width=0.5)
        ax.text(i, v + 1.5, f"{v:g}%", ha="center", fontsize=11, fontweight="bold")
    ax.set_xticks(range(3)); ax.set_xticklabels([x[0] for x in items])
    ax.set_ylim(0, 100); ax.set_ylabel("AI share of deal value, %")
    finish(fig, ax, "09_venture_ai_share.png",
           "AI took 83% of US venture dollars in 2026: a record $516B in nine months, with few exits",
           "US total $515.8B Jan-Sep 2026; Nvidia alone put ~$58B into stakes in its fiscal nine months (periods differ)",
           "Sources: PitchBook-NVCA Venture Monitor Q3 2026; IBTimes (global Q3 2026 data); Nvidia filings.")


# ------------------------------------------------------------------ 10. Rates sensitivity
def chart_rates():
    r = np.linspace(0.06, 0.13, 200)
    cf = np.concatenate([np.linspace(0, 1, 9)[1:], np.ones(7)])        # ramp for 8 years, then flat, 15y [A]
    t = np.arange(1, len(cf) + 1)
    pv = lambda x: np.sum(cf / (1 + x) ** t)
    y = np.array([pv(x) for x in r]); y = y / pv(0.09) * 100
    feb, nov = 0.0407 + 0.04, 0.0500 + 0.04
    chg = pv(nov) / pv(feb) - 1
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.plot(r * 100, y, color=BLUE)
    for x, lab, c, dy in ((feb, "Feb 2026\n10Y 4.07%", AQUA, 12), (nov, "Nov 2026\n10Y ~5.0%", RED, -26)):
        ax.plot(x * 100, pv(x) / pv(0.09) * 100, "o", color=c, ms=9, mfc=SURF, mew=2)
        ax.annotate(lab, (x * 100, pv(x) / pv(0.09) * 100), (x * 100 + 0.35, pv(x) / pv(0.09) * 100 + dy),
                    fontsize=9.5, color=INK, arrowprops=dict(arrowstyle="-", color=c))
    ax.text(9.6, 112, f"Same cash flows, +93bp on the 10-year:\nPV falls {abs(chg):.1%}", fontsize=10.5, color=INK, fontweight="bold")
    ax.set_xlabel("Discount rate = 10-year Treasury + 4% equity risk premium, %")
    ax.set_ylabel("PV of cash flows (index, 9% = 100)")
    finish(fig, ax, "10_rate_sensitivity.png",
           "Back-loaded AI cash flows are long-duration assets: rates matter",
           "Illustrative cash flows: ramp 8 years, flat to year 15. Context: Sep CPI 3.7% y/y, Oct +0.4% m/m",
           "Rates: Trading Economics (Feb 2026), Treasury/press (Nov 10, 2026). Cash-flow shape is an illustration, not a forecast.")
    print(f"[rates] PV change Feb->Nov 2026 at same cash flows: {chg:.1%}")


if __name__ == "__main__":
    chart_telecom_vs_ai()
    chart_concentration()
    chart_regression()
    chart_heatmap()
    chart_scenarios()
    chart_depreciation()
    chart_nvidia()
    chart_openai()
    chart_venture()
    chart_rates()
