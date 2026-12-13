# Markets Lab · Annual Outlook 2026/27

**The Year Everything Repriced.** A 59-page global markets and Türkiye outlook (30 pages global, 20 pages Turkey), built end to end in Python from public data.

- Report: [`report/Markets_Lab_Outlook_2026.pdf`](report/Markets_Lab_Outlook_2026.pdf)
- Medium version: [`medium/article.md`](medium/article.md)
- Charts: [`output/charts/`](output/charts) · Tables: [`output/tables/`](output/tables) · Key numbers: [`output/metrics.json`](output/metrics.json)

## What's inside

| Section | Analysis | Module |
|---|---|---|
| Macro | US CPI vs 10y and real yields, Fed path vs Dec 2026 SEP, oil to CPI pass-through regression, equal-weight dollar index | `a1_macro.py` |
| Equities | Shiller CAPE history and percentile, CAPE vs 10y forward real returns (1881-2016), excess CAPE yield, what happens after 10% drawdowns, AI capex | `a2_equities.py` |
| Gold | Real gold vs 1980, three great gold peaks compared, rolling gold vs real-yield beta, central bank buying, IMF COFER reserve shares | `a3_gold.py` |
| Geopolitics | Brent during the Iran war, 1990 vs 2022 vs 2026 oil shocks, VIX regimes | `a4_geo.py` |
| Türkiye | Disinflation, 3m annualised CPI, real policy rate (Fisher), TCMB forecast drift, real lira appreciation, carry trade P&L in USD, BIST in TL/real/USD, reserves, CDS, local yields, current account and energy rule of thumb, fund crisis, GDP | `a5_turkey.py` |
| Outlook | 2026 scoreboard, 10-year return assumptions, 2027 global and Turkey scenarios | `a6_outlook.py` |
| Cross-asset | Earnings vs multiple, stock-bond correlation since 1950, returns by inflation regime since 1900, gold/oil, Brent-WTI, Turkish saver's real returns | `a7_extra.py` |

## Run it

```bash
pip install -r requirements.txt
python -m src.fetch            # open datasets from github.com/datasets
python -m src.fetch --live     # optional: Yahoo Finance, FRED, TCMB EVDS (set EVDS_API_KEY)
python -m src.run_all          # all analyses -> output/
python report/build.py         # PDF via headless Chrome
```

## Data

- **Market series** are pulled from the open datasets at [github.com/datasets](https://github.com/datasets), which mirror FRED, EIA, the Federal Reserve (H.10, H.15), Cboe, BLS, Robert Shiller and the World Bank. They are current to early December 2026.
- **Turkey and event data** (TÜİK CPI, TCMB decisions and reserves, BoP, Borsa İstanbul closes, CDS, bond yields, Fed/ECB/BoJ decisions, IMF COFER, WGC) are stored point by point with a source URL for every row in [`data/curated/curated_2026.csv`](data/curated/curated_2026.csv).
- Methodology notes and limitations are on the appendix pages of the PDF.

## Layout

```
outlook_2026/
├── data/curated/curated_2026.csv   # sourced data points (date, series, value, unit, note, source)
├── src/
│   ├── fetch.py                    # downloads raw data
│   ├── common.py                   # paths, chart style, metric store
│   ├── run_all.py
│   └── analysis/a1_macro.py ... a7_extra.py
├── output/charts | tables | metrics.json
├── report/                         # content files + build.py -> PDF
└── medium/article.md
```

*Independent research by Mehmet Ali Arı. Not investment advice. Data to 11 December 2026 unless stated.*
