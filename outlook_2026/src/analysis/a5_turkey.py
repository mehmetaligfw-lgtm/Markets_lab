"""Turkey deep dive: disinflation, real rates, the lira's managed path,
carry returns, BIST in real terms, reserves, external balance, the fund crisis."""
import numpy as np
import pandas as pd

from ..common import (AQUA, BLUE, GREEN, GREY, MUTED, NAVY, ORANGE, RED, VIOLET,
                      YELLOW, cseries, curated, date_axis, end_label, fig, metric,
                      raw, save, table)


def me(s: pd.Series) -> pd.Series:
    s = s.copy()
    s.index = s.index.to_period("M").to_timestamp("M")
    return s


def tr_cpi_index() -> pd.Series:
    mom = me(cseries("tr_cpi_mom"))
    idx = (1 + mom / 100).cumprod()
    return idx / idx.loc["2025-12-31"] * 100


def us_cpi_index() -> pd.Series:
    c = raw("us_cpi_monthly.csv", parse_dates=["Date"]).set_index("Date")["Index"]
    c = c.asfreq("MS").interpolate()
    c.index = c.index.to_period("M").to_timestamp("M")
    return c / c.loc["2025-12-31"] * 100


def policy_monthly(end="2026-12-31") -> pd.Series:
    p = cseries("tr_policy_rate")
    days = pd.date_range("2025-01-01", end, freq="D")
    return p.reindex(days, method="ffill").resample("ME").mean()


def run():
    yoy = me(cseries("tr_cpi_yoy"))
    mom = me(cseries("tr_cpi_mom"))
    ann3 = ((1 + mom / 100).rolling(3).apply(np.prod, raw=True) ** 4 - 1) * 100
    metric("tr_cpi_yoy_last", float(yoy.iloc[-1]))
    metric("tr_cpi_ytd_nov", 28.94)
    metric("tr_cpi_3m_ann_last", float(ann3.iloc[-1]))
    metric("tr_cpi_2026_avg_mom", float(mom.loc["2026"].mean()))
    metric("tr_cpi_2025_avg_mom_feb_dec", float(mom.loc["2025-02":"2025-12"].mean()))

    # --------------------------------------------- disinflation stalled
    f, ax = fig()
    ax.bar(mom.index, mom.values, width=20, color=[ORANGE if d.year == 2026 else GREY for d in mom.index],
           label="Monthly CPI, %")
    ax2y = yoy / 10  # same axis trick avoided: plot yoy on its own chart below
    ax.set_ylabel("% m/m")
    ax.set_title("Monthly inflation: January resets and an April energy hit")
    date_axis(ax, "%b %y", 3)
    for d, v in mom.items():
        if v > 4:
            ax.text(d, v + 0.1, f"{v:.1f}", ha="center", fontsize=7.5, color=NAVY)
    save(f, "t_cpi_mom", "TÜİK via TCMB inflation tables")

    f, ax = fig()
    ax.plot(yoy.index, yoy.values, color=NAVY, label="Headline CPI, % y/y")
    ax.plot(ann3.index, ann3.values, color=ORANGE, lw=1.4, ls="--", label="3-month annualised")
    pr = policy_monthly("2026-11-30").reindex(yoy.index)
    ax.step(pr.index, pr.values, where="post", color=BLUE, lw=1.6, label="Policy rate (monthly avg)")
    ax.axhline(24, color=RED, ls=":", lw=1.2)
    ax.text(yoy.index[0], 24.6, "2026 interim target 24% (was 16%)", color=RED, fontsize=8)
    ax.legend(loc="upper right", ncol=1)
    ax.set_title("Disinflation hit a wall at 30%")
    date_axis(ax, "%b %y", 3)
    save(f, "t_cpi_yoy", "TÜİK, TCMB; 3m annualised compounded from monthly prints; Markets Lab")

    # --------------------------------------------- real policy rate
    real = ((1 + pr / 100) / (1 + yoy / 100) - 1) * 100
    real3 = ((1 + pr / 100) / (1 + ann3 / 100) - 1) * 100
    metric("tr_real_rate_expost_last", float(real.dropna().iloc[-1]))
    metric("tr_real_rate_vs3m_last", float(real3.dropna().iloc[-1]))
    metric("tr_real_rate_expost_dec25", float(real.loc["2025-12-31"]))
    f, ax = fig(7.2, 3.5)
    r = real.loc["2025":].dropna()
    ax.bar(r.index, r.values, width=20, color=[BLUE if v > 0 else RED for v in r.values])
    ax.axhline(0, color=MUTED, lw=0.8)
    for d, v in r.iloc[-1:].items():
        ax.text(d, v + 0.2, f"{v:.1f}%", ha="center", fontsize=8.5, color=NAVY, fontweight="semibold")
    ax.set_title("Ex-post real policy rate: positive all year, below the 2025 peak")
    ax.set_ylabel("%")
    date_axis(ax, "%b %y", 2)
    save(f, "t_real_rate", "TCMB, TÜİK; (1+policy)/(1+CPI y/y)-1; Markets Lab")

    # --------------------------------------------- CBRT credibility: forecast drift
    fc = cseries("tr_cbrt_fcst_2026")
    f, ax = fig(7.2, 3.5)
    labels = ["Feb (ER-I)", "May (ER-II)", "Aug (ER-III)", "Nov (ER-IV)"]
    ax.bar(labels, fc.values, color=[GREY, GREY, GREY, ORANGE], width=0.55)
    for i, v in enumerate(fc.values):
        ax.text(i, v + 0.5, f"{v:.1f}%", ha="center", fontsize=9, color=NAVY, fontweight="semibold")
    ax.axhline(30.08, color=RED, ls=":", lw=1.2)
    ax.text(-0.4, 30.6, "Nov actual 30.1%", color=RED, fontsize=8)
    ax.set_ylim(0, 35)
    ax.set_title("TCMB's year-end 2026 CPI forecast, report by report")
    save(f, "t_cbrt_fcst", "TCMB Inflation Reports 2026-I to IV (Feb figure is the 15-21% band midpoint)")

    # --------------------------------------------- lira: nominal vs real
    fx = me(cseries("tr_usdtry"))
    fx = fx[fx.index <= "2026-10-31"]
    trc, usc = tr_cpi_index(), us_cpi_index()
    rer = (fx / fx.iloc[0]) / (trc / usc).reindex(fx.index) * 100
    # rer < 100 => lira stronger in real terms (USDTRY rose less than the CPI gap)
    metric("try_real_appreciation_oct", float((100 / rer.iloc[-1] - 1) * 100))
    usdtry_last = cseries("tr_usdtry").iloc[-1]
    metric("usdtry_last", float(usdtry_last))
    metric("usdtry_ytd", float((usdtry_last / 42.95 - 1) * 100))
    metric("try_vs_usd_ytd", float((42.95 / usdtry_last - 1) * 100))
    f, ax = fig()
    nom = fx / fx.iloc[0] * 100
    gap = (trc / usc).reindex(fx.index) * 100
    ax.plot(nom.index, nom.values, color=NAVY, marker="o", ms=3.5, label="USD/TRY")
    ax.plot(gap.index, gap.values, color=ORANGE, marker="o", ms=3.5, label="TR CPI ÷ US CPI")
    ax.fill_between(nom.index, nom.values, gap.values, color=AQUA, alpha=0.15, lw=0,
                    label="Real lira appreciation")
    end_label(ax, nom.index[-1], nom.iloc[-1], f"{nom.iloc[-1]:.0f}", NAVY)
    end_label(ax, gap.index[-1], gap.iloc[-1], f"{gap.iloc[-1]:.0f}", ORANGE)
    ax.set_ylabel("Dec 2025 = 100")
    ax.legend(loc="upper left")
    ax.set_title("The crawling peg: the lira fell, but slower than prices rose")
    date_axis(ax, "%b %y", 2)
    save(f, "t_lira_real", "TCMB rates, TÜİK and BLS CPI; Markets Lab")

    # --------------------------------------------- carry trade P&L in USD
    fx_full = me(cseries("tr_usdtry"))
    fx_full.index = list(fx_full.index[:-1]) + [pd.Timestamp("2026-12-11")]
    pol = cseries("tr_policy_rate")
    fed = pd.Series({pd.Timestamp("2025-12-10"): 3.625, pd.Timestamp("2026-09-16"): 3.875,
                     pd.Timestamp("2026-12-09"): 4.125})
    rows, cum_c, cum_u = [], 1.0, 1.0
    dates = fx_full.index
    for i in range(1, len(dates)):
        d0, d1 = dates[i - 1], dates[i]
        days = (d1 - d0).days
        r_try = pol[pol.index <= d0].iloc[-1] / 100
        r_usd = fed[fed.index <= d0].iloc[-1] / 100
        gross_try = (1 + r_try * days / 365) * fx_full.iloc[i - 1] / fx_full.iloc[i]
        gross_usd = 1 + r_usd * days / 365
        cum_c *= gross_try
        cum_u *= gross_usd
        rows.append([d1, (gross_try - 1) * 100, (gross_usd - 1) * 100, (cum_c - 1) * 100, (cum_u - 1) * 100])
    ct = pd.DataFrame(rows, columns=["date", "try_leg_usd_pct", "usd_cash_pct", "cum_try_usd", "cum_usd"]).set_index("date")
    table(ct.round(2), "carry_2026")
    metric("carry_cum_usd_ret", float(ct.cum_try_usd.iloc[-1]))
    metric("carry_excess_vs_usd", float(ct.cum_try_usd.iloc[-1] - ct.cum_usd.iloc[-1]))
    metric("carry_worst_month", float(ct.try_leg_usd_pct.min()))
    f, ax = fig(7.2, 3.5)
    ax.plot(ct.index, ct.cum_try_usd, color=AQUA, marker="o", ms=3.5, label="TRY cash at policy rate, in USD")
    ax.plot(ct.index, ct.cum_usd, color=NAVY, marker="o", ms=3.5, label="USD cash at Fed funds")
    end_label(ax, ct.index[-1], ct.cum_try_usd.iloc[-1], f"{ct.cum_try_usd.iloc[-1]:.1f}%", AQUA)
    end_label(ax, ct.index[-1], ct.cum_usd.iloc[-1], f"{ct.cum_usd.iloc[-1]:.1f}%", NAVY)
    ax.set_ylabel("Cumulative return since 31 Dec 2025, %")
    ax.legend(loc="upper left")
    ax.set_title("The carry trade still paid, even in a war year")
    date_axis(ax, "%b", 2)
    save(f, "t_carry", "TCMB policy rate, Fed target midpoint, month-end USD/TRY; simple accrual, before costs and taxes; Markets Lab")

    # --------------------------------------------- BIST: nominal, USD, real
    bist = cseries("tr_bist100")
    fxmap = {"2025-12-31": 42.95, "2026-06-30": 46.64, "2026-12-11": 51.21}
    tl = {k: bist.loc[k] for k in fxmap}
    usd = {k: tl[k] / v for k, v in fxmap.items()}
    ytd_tl = (tl["2026-12-11"] / tl["2025-12-31"] - 1) * 100
    ytd_usd = (usd["2026-12-11"] / usd["2025-12-31"] - 1) * 100
    ytd_real = ((1 + ytd_tl / 100) / 1.2894 - 1) * 100
    metric("bist_ytd_tl", float(ytd_tl))
    metric("bist_ytd_usd", float(ytd_usd))
    metric("bist_ytd_real_tl", float(ytd_real))
    metric("bist_usd_now", float(usd["2026-12-11"]))
    metric("bist_h1_tl", float((tl["2026-06-30"] / tl["2025-12-31"] - 1) * 100))
    metric("bist_h2_tl", float((tl["2026-12-11"] / tl["2026-06-30"] - 1) * 100))
    f, ax = fig(7.2, 3.5)
    cats = ["Nominal TL", "Real TL (CPI)", "In USD"]
    vals = [ytd_tl, ytd_real, ytd_usd]
    bars = ax.bar(cats, vals, color=[BLUE, ORANGE, RED], width=0.5)
    for b_, v in zip(bars, vals):
        ax.text(b_.get_x() + b_.get_width() / 2, v - 1.0, f"{v:.1f}%", ha="center", va="top",
                fontsize=10, color=NAVY, fontweight="bold")
    ax.set_ylim(-30, 2)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_title("BIST 100 in 2026: same index, three very different years")
    save(f, "t_bist_three", "Borsa İstanbul closes, TCMB USD/TRY, TÜİK CPI (Dec 2025 to Nov 2026); to 11 Dec 2026")

    f, ax = fig()
    ax.plot(bist.index, bist.values, color=NAVY, marker="o", ms=4)
    for d, lab, dy in [("2026-02-10", "Feb high\n~14,000", 8), ("2026-06-30", "H1 +25%", 8),
                       ("2026-11-25", "Nov low 10,656", 14), ("2026-12-11", "10,776", 8)]:
        ax.annotate(lab, (pd.Timestamp(d), bist.loc[d]), xytext=(-10, dy), textcoords="offset points",
                    fontsize=8, color=NAVY)
    ax.axvspan(pd.Timestamp("2026-09-15"), pd.Timestamp("2026-09-30"), color=RED, alpha=0.12)
    ax.text(pd.Timestamp("2026-09-01"), 11300, "fund\ncrisis", fontsize=8, color=RED, ha="right")
    ax.set_title("BIST 100: round trip, with a detour through the fund crisis")
    date_axis(ax, "%b %y", 2)
    save(f, "t_bist_path", "Borsa İstanbul closes from Bloomberg HT, CNBC-e, Endeks24; some points derived from reported % moves")

    # --------------------------------------------- reserves
    f, ax = fig(7.2, 3.5)
    lab = ["26 Dec 2025", "4 Dec 2026"]
    gold = [116.9, 85.8]
    fxr = [76.98, 46.9]
    ax.bar(lab, gold, color=YELLOW, width=0.5, label="Gold")
    ax.bar(lab, fxr, bottom=gold, color=BLUE, width=0.5, label="FX")
    gross = [193.9, 140.2]
    for i in range(2):
        ax.text(i, gold[i] + fxr[i] + 4, f"USD {gross[i]:.1f}bn gross", ha="center", fontsize=9, color=NAVY, fontweight="semibold")
    ax.text(1.32, 60, "net ex-swap:\nUSD 67.5bn to 0.3bn", fontsize=8.5, color=RED)
    ax.set_ylim(0, 225)
    ax.set_xlim(-0.6, 1.9)
    ax.legend(loc="upper right")
    ax.set_title("TCMB reserves: gold price fall plus FX selling")
    save(f, "t_reserves", "TCMB weekly reserves; gross also includes SDR, IMF position and other assets; peak USD 218.2bn on 30 Jan 2026")
    metric("tr_res_peak", 218.2)
    metric("tr_res_now", 140.2)
    metric("tr_res_drop_from_peak", 218.2 - 140.2)

    # --------------------------------------------- CDS and bonds
    cds = cseries("tr_cds5y")
    f, ax = fig(7.2, 3.5)
    ax.plot(cds.index, cds.values, color=VIOLET, marker="o", ms=4)
    for d, v in cds.items():
        ax.text(d, v + 6, f"{v:.0f}", fontsize=7.5, ha="center", color=VIOLET)
    ax.set_ylim(180, 340)
    ax.set_ylabel("bp")
    ax.set_title("5y CDS: from a 7-year low to the war, back, then the fund crisis")
    date_axis(ax, "%b %y", 2)
    save(f, "t_cds", "S&P Global, World Government Bonds and AA via Forbes TR, Bloomberg HT, AA")

    y2, y10 = cseries("tr_2y"), cseries("tr_10y")
    f, ax = fig(7.2, 3.5)
    ax.plot(y2.index, y2.values, color=ORANGE, marker="o", ms=4, label="2y benchmark")
    ax.plot(y10.index, y10.values, color=NAVY, marker="o", ms=4, label="10y benchmark")
    pol = cseries("tr_policy_rate").loc["2025-12":]
    pol = pd.concat([pol, pd.Series({pd.Timestamp("2026-12-11"): 36.0})])
    ax.step(pol.index, pol.values, where="post", color=BLUE, lw=1.3, ls="--", label="Policy rate")
    ax.legend(loc="lower right")
    ax.set_title("Local bonds: the curve says 'not so fast' to rate cuts")
    ax.set_ylabel("%")
    date_axis(ax, "%b %y", 2)
    save(f, "t_yields", "Gedik DİBS bulletins, Endeks24, Halk Yatırım; TCMB")

    # --------------------------------------------- current account + energy rule of thumb
    ca = cseries("tr_ca_12m")
    b = raw("brent_daily.csv", parse_dates=["Date"]).set_index("Date")["Price"]
    b25, b26 = b.loc["2025"].mean(), b.loc["2026"].mean()
    elast = 0.75
    bill = 47.2
    extra = bill * elast * (b26 / b25 - 1)
    per10 = bill * elast * 10 / b25
    metric("tr_energy_extra_2026", float(extra))
    metric("tr_energy_per10", float(per10))
    f, ax = fig(7.2, 3.5)
    ax.bar([d.strftime("%b %y") for d in ca.index], -ca.values, color=[ORANGE] * len(ca), width=0.5)
    for i, v in enumerate(-ca.values):
        ax.text(i, v + 0.8, f"${v:.1f}bn", ha="center", fontsize=9, color=NAVY)
    ax.set_ylim(0, 48)
    ax.set_title("12-month current account deficit peaked in August")
    ax.set_ylabel("USD bn")
    save(f, "t_ca", "TCMB balance of payments; monthly surpluses July to October 2026")

    # --------------------------------------------- long-run inflation (World Bank)
    wb = raw("wb_inflation.csv")
    wb = wb[wb["Country Code"] == "TUR"].set_index("Year")["Inflation"]
    f, ax = fig(7.2, 3.5)
    ax.bar(wb.index, wb.values, color=[ORANGE if y >= 2022 else GREY for y in wb.index], width=0.8)
    ax.set_title("Turkey CPI since 1960: the third high-inflation era")
    ax.set_ylabel("% y/y, annual average")
    save(f, "t_inflation_history", "World Bank WDI via github.com/datasets/inflation")
    metric("tr_infl_1990s_avg", float(wb.loc[1990:1999].mean()))

    # --------------------------------------------- GDP
    gdp = cseries("tr_gdp_yoy")
    f, ax = fig(7.2, 3.4)
    ql = ["Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"]
    ax.bar(ql, gdp.values, color=[GREY, GREY, BLUE, BLUE, BLUE], width=0.5)
    for i, v in enumerate(gdp.values):
        ax.text(i, v + 0.08, f"{v:.1f}%", ha="center", fontsize=9, color=NAVY)
    ax.set_ylim(0, 4.6)
    ax.set_title("Growth slowed but never broke: 25 straight quarters of expansion")
    save(f, "t_gdp", "TÜİK quarterly GDP (y/y, chain-linked), Q2 2026 revised")

    # --------------------------------------------- fund crisis
    f, ax = fig(7.2, 3.4)
    ax.bar(["31 Aug 2026", "28 Sep 2026"], [3581, 2799], color=[BLUE, RED], width=0.45)
    for i, v in enumerate([3581, 2799]):
        ax.text(i, v + 60, f"TRY {v/1000:.2f}tn", ha="center", fontsize=9.5, color=NAVY, fontweight="semibold")
    ax.set_ylim(0, 4200)
    ax.set_title("Money market fund assets, before and after the September run")
    save(f, "t_mmf", "TEFAS via Bloomberg HT (H. Bürümcekçi calculations)")
