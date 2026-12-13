"""Extra cross-asset work: earnings vs multiples, stock-bond correlation,
returns by inflation regime, gold/oil, Brent-WTI, and the Turkish saver's menu."""
import numpy as np
import pandas as pd

from ..common import (AQUA, BLUE, GREEN, GREY, MUTED, NAVY, ORANGE, RED, VIOLET,
                      YELLOW, cseries, date_axis, end_label, fig, metric, raw, save,
                      table)
from .a2_equities import shiller
from .a3_gold import gold_m


def run():
    d = shiller()

    # ---------------------------------------------- earnings vs price
    e = d["Earnings"].dropna()
    p = d["SP500"]
    s = pd.concat({"price": p, "eps": e}, axis=1).loc["2024-01":].dropna()
    idx = s / s.iloc[0] * 100
    pe = (s.price / s.eps)
    metric("pe_trailing_start_2026", float(pe.loc["2026-01-01"]))
    metric("pe_trailing_last", float(pe.iloc[-1]))
    metric("pe_last_date", str(pe.index[-1].date()))
    metric("eps_growth_dec25_to_last", float((s.eps.iloc[-1] / s.eps.loc["2025-12-01"] - 1) * 100))
    metric("price_growth_dec25_to_last", float((s.price.iloc[-1] / s.price.loc["2025-12-01"] - 1) * 100))
    f, ax = fig()
    ax.plot(idx.index, idx.price, color=NAVY, label="S&P 500 (monthly avg)")
    ax.plot(idx.index, idx.eps, color=AQUA, label="Trailing 12m reported earnings")
    end_label(ax, idx.index[-1], idx.price.iloc[-1], f"{idx.price.iloc[-1]:.0f}", NAVY)
    end_label(ax, idx.index[-1], idx.eps.iloc[-1], f"{idx.eps.iloc[-1]:.0f}", AQUA)
    ax.set_ylabel("Jan 2024 = 100")
    ax.legend(loc="upper left")
    ax.set_title("Earnings did the heavy lifting in 2026; the multiple shrank")
    date_axis(ax, "%b %y", 4)
    save(f, "g_earnings_price", "Shiller monthly data via github.com/datasets/s-and-p-500 (earnings to Sep 2026); Markets Lab")

    # ---------------------------------------------- stock-bond correlation
    rp = d["SP500"]
    dv = d["Dividend"].ffill()
    sret = (rp + dv / 12) / rp.shift(1) - 1
    y = d["Long Interest Rate"]
    bret = -8 * y.diff() / 100 + y.shift(1) / 1200  # 8y duration approximation
    cpi = d["Consumer Price Index"]
    infl = (cpi / cpi.shift(12) - 1) * 100
    corr = sret.rolling(36).corr(bret).loc["1950":]
    metric("sb_corr_last", float(corr.iloc[-1]))
    metric("sb_corr_2000_2020_avg", float(corr.loc["2000":"2020"].mean()))
    f, ax = fig()
    hi = (infl.loc["1950":] > 3)
    ax.fill_between(corr.index, -1, 1, where=hi.reindex(corr.index).fillna(False), color=ORANGE, alpha=0.10, lw=0,
                    label="US CPI above 3%")
    ax.plot(corr.index, corr.values, color=NAVY, lw=1.3, label="36m correlation, stocks vs Treasuries")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_ylim(-1, 1)
    end_label(ax, corr.index[-1], corr.iloc[-1], f"{corr.iloc[-1]:+.2f}", NAVY)
    ax.legend(loc="lower left")
    ax.set_title("When inflation runs hot, bonds stop hedging stocks")
    date_axis(ax, "%Y")
    save(f, "g_stock_bond_corr", "Shiller data; bond return approximated from 10y yield with 8-year duration; Markets Lab")

    # ---------------------------------------------- returns by inflation regime
    rprice = d["Real Price"]
    rdiv = d["Real Dividend"].ffill()
    tr = (rprice + rdiv / 12).div(rprice.shift(1)).fillna(1).cumprod()
    f12 = (tr.shift(-12) / tr - 1) * 100
    df = pd.concat({"infl": infl, "f12": f12, "chg": infl - infl.shift(6)}, axis=1).loc["1900":"2025"].dropna()
    bins = [-50, 0, 2, 3, 4, 6, 100]
    labels = ["<0%", "0-2%", "2-3%", "3-4%", "4-6%", ">6%"]
    df["b"] = pd.cut(df.infl, bins, labels=labels)
    g = df.groupby("b", observed=True).f12.agg(["median", "count", lambda x: (x > 0).mean() * 100])
    g.columns = ["median_real_12m", "months", "pct_positive"]
    table(g.round(1), "returns_by_inflation")
    rising = df[(df.infl.between(3, 4.5)) & (df.chg > 0)].f12.median()
    falling = df[(df.infl.between(3, 4.5)) & (df.chg < 0)].f12.median()
    metric("ret_infl_3_45_rising", float(rising))
    metric("ret_infl_3_45_falling", float(falling))
    f, ax = fig(7.2, 3.1)
    cols = [BLUE, BLUE, BLUE, ORANGE, RED, RED]
    bars = ax.bar(g.index.astype(str), g.median_real_12m, color=cols, width=0.6)
    for b_, v, n in zip(bars, g.median_real_12m, g.months):
        ax.text(b_.get_x() + b_.get_width() / 2, v + (0.4 if v >= 0 else -0.4), f"{v:.1f}%",
                ha="center", va="bottom" if v >= 0 else "top", fontsize=9, color=NAVY, fontweight="semibold")
        ax.text(b_.get_x() + b_.get_width() / 2, -6.6, f"n={n}", ha="center", fontsize=7.5, color=MUTED)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_ylim(-7.5, 12)
    ax.set_xlabel("US CPI inflation at the start (y/y)")
    ax.set_ylabel("Median next-12m real return, %")
    ax.set_title("S&P 500 real returns by starting inflation, 1900-2025")
    save(f, "g_infl_regimes", "Shiller real total return index; monthly start dates; Markets Lab")

    # ---------------------------------------------- gold / oil ratio
    b = raw("brent_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"].resample("MS").mean()
    gm = gold_m()
    ratio = (gm / b).dropna().loc["1990":]
    metric("gold_oil_last", float(ratio.iloc[-1]))
    metric("gold_oil_median", float(ratio.median()))
    metric("gold_oil_2025_peak", float(ratio.loc["2025"].max()))
    metric("gold_oil_2026_min", float(ratio.loc["2026"].min()))
    metric("gold_oil_2026_min_date", str(ratio.loc["2026"].idxmin().date()))
    f, ax = fig()
    ax.plot(ratio.index, ratio.values, color=YELLOW, lw=1.4)
    ax.axhline(ratio.median(), color=GREY, ls="--", lw=1)
    ax.text(ratio.index[6], ratio.median() + 2, f"median since 1990: {ratio.median():.0f} barrels per ounce", fontsize=8, color=MUTED)
    end_label(ax, ratio.index[-1], ratio.iloc[-1], f"{ratio.iloc[-1]:.0f}", ORANGE)
    ax.set_ylabel("Barrels of Brent per ounce of gold")
    ax.set_title("Gold/oil ratio: halved from its 2025 record, still double the average")
    date_axis(ax, "%Y")
    save(f, "g_gold_oil", "LBMA gold and EIA Brent spot monthly averages via github.com/datasets; Markets Lab")

    # ---------------------------------------------- Brent-WTI spread
    w = raw("wti_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"]
    bd = raw("brent_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"]
    spr = (bd - w).dropna().loc["2024":]
    metric("brent_wti_2025_avg", float(spr.loc["2025"].mean()))
    metric("brent_wti_2026_avg", float(spr.loc["2026"].mean()))
    metric("brent_wti_2026_max", float(spr.loc["2026"].max()))
    f, ax = fig(7.2, 3.0)
    ax.fill_between(spr.index, 0, spr.values, color=BLUE, alpha=0.25, lw=0)
    ax.plot(spr.index, spr.rolling(10).mean(), color=NAVY, lw=1.4, label="10-day average")
    ax.axvline(pd.Timestamp("2026-02-28"), color=RED, lw=0.9)
    ax.set_ylabel("USD per barrel")
    ax.legend(loc="upper left")
    ax.set_title("Brent minus WTI: the war priced in the Atlantic, not in Texas")
    date_axis(ax, "%b %y", 4)
    save(f, "g_brent_wti", "EIA spot prices via github.com/datasets/oil-prices; Markets Lab")

    # ---------------------------------------------- Turkish saver's menu, 2026
    pol = cseries("tr_policy_rate")
    days = pd.date_range("2026-01-01", "2026-12-11", freq="D")
    daily = pol.reindex(pol.index.union(days)).ffill().reindex(days)
    tl_cash = float(np.prod(1 + daily.values / 100 / 365) - 1) * 100
    usd = (51.21 / 42.95 - 1) * 100
    eur = (55.43 / 50.38 - 1) * 100
    gram_start = 4354.15 * 42.95 / 31.1035
    gram_now = 6076.90
    gold_tl = (gram_now / gram_start - 1) * 100
    bist = (10775.95 / 11261.52 - 1) * 100
    cpi_ytd = 28.94
    menu = pd.Series({"TL cash at policy rate": tl_cash, "US dollar": usd, "Euro": eur,
                      "Gram gold (TL)": gold_tl, "BIST 100": bist})
    real = ((1 + menu / 100) / (1 + cpi_ytd / 100) - 1) * 100
    out = pd.DataFrame({"nominal_tl_pct": menu, "real_pct": real}).round(1)
    table(out, "tr_saver_menu_2026")
    for k_, v in real.items():
        metric("saver_real_" + k_.split()[0].lower(), float(v))
    metric("saver_tl_cash_nominal", tl_cash)
    metric("saver_gold_tl_nominal", gold_tl)
    f, ax = fig(7.2, 3.2)
    r = real.sort_values()
    ax.barh(r.index, r.values, color=[GREEN if v > 0 else RED for v in r.values], height=0.55)
    for i, (k_, v) in enumerate(r.items()):
        ax.text(v + (0.8 if v >= 0 else -0.8), i, f"{v:+.1f}%  (nominal {menu[k_]:+.1f}%)",
                va="center", ha="left" if v >= 0 else "right", fontsize=8.5, color=NAVY)
    ax.axvline(0, color=MUTED, lw=0.8)
    ax.set_xlim(-48, 22)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    ax.set_title("A Turkish saver's 2026: real returns in lira, after inflation")
    save(f, "t_saver_menu", "TCMB, Borsa İstanbul, Kapalıçarşı gram gold (Bloomberg HT); CPI Dec 2025 to Nov 2026 (28.94%); to 11 Dec 2026")

    # ---------------------------------------------- 10y assumptions chart
    lt = pd.Series({"US equities": 3.3, "US 60/40": 4.0, "Gold": 3.0, "US cash": 3.8, "US 10y Treasury": 5.0}).sort_values()
    f, ax = fig(7.2, 2.6)
    ax.barh(lt.index, lt.values, color=[ORANGE if "equities" in k_ else BLUE for k_ in lt.index], height=0.55)
    for i, v in enumerate(lt.values):
        ax.text(v + 0.06, i, f"{v:.1f}%", va="center", fontsize=9, color=NAVY, fontweight="semibold")
    ax.set_xlim(0, 6)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    ax.set_title("Markets Lab 10-year expected returns (USD, nominal, % p.a.)")
    save(f, "g_ltcma", "Markets Lab assumptions; see table and src/analysis/a6_outlook.py")
