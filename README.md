# Markets_lab

This is my personal study of markets, quantitative finance, investment banking and venture capital. Everything here was done as practice, using real or close to real market data. None of it is investment advice.

Medium: https://medium.com/@mali20003 · LinkedIn: https://www.linkedin.com/in/mehmet-ali-ar%C4%B1-a24991227/

## What is in here

| Folder | What it is |
|---|---|
| `marketslab/` | A small Python library I wrote to learn the maths: bonds, curves, FX forwards and carry, option pricing, VaR. Tested against textbook examples (Hull, Fabozzi). |
| `analysis/fx_hedge_thy/` | Turkish Airlines: 2027 jet fuel and FX hedge proposal |
| `analysis/fx_hedge_marti/` | Marti: TL revenue vs USD debt and capex, hedge proposal |
| `analysis/trade_ideas/` | Three trade ideas: long US 2y, long TRY carry, gold call spread |
| `analysis/risk_report/` | VaR, expected shortfall and stress tests for the three ideas as one book |
| `gold-quant-analysis/` | Earlier study of gold |
| `Markets lab/` | Code for "The entire AI market on one page" article |
| `data/` | Snapshot of the market data used (FRED, Yahoo Finance) and policy rates |
| `docs/WORKLOG.md` | Step by step notes on how the work was done, including mistakes I caught |

The two hedge studies look at the same lira from opposite sides: THY earns hard currency and pays lira costs, Marti earns lira and owes dollars. The same rolling forward that cost Marti money every quarter would have paid THY.

## Headline findings
* **THY:** a 30% swaps + 20% zero cost collar programme cuts the 95th percentile 2027 fuel bill from about $16.8bn to $14.0bn in simulation, with no upfront premium.
* **Marti:** a 30% lira shock would push one quarter of EBITDA below total financial expense, but cash interest (about $2m a quarter, the rest is PIK) stays covered. Forwards cost about 31% a year and lost money in 11 of 12 quarters since Dec 2023. USD cash plus a small tail option is the cheaper protection.
* **Risk report:** VaR says the TRY carry is 4% of the risk, the stress test says it is the largest single loss. For a managed currency, stress tests matter more.

## How to run
```bash
pip install -r requirements.txt
pytest                                   # library tests
python analysis/fx_hedge_thy/thy_hedge.py
python analysis/fx_hedge_marti/marti_hedge.py
python analysis/trade_ideas/trade_ideas.py
python analysis/risk_report/risk_report.py   # needs trade_ideas first
```
Each script writes its charts to a `charts/` folder next to it and its numbers to CSV files.

## Library at a glance
```python
from marketslab import fixed_income as fi, fx, options

fi.dv01(0.0475, 2, 0.0474) * 100_000           # DV01 of $10m face 2y, in USD
fx.forward_rate(50.86, 0.36, 0.04, 0.25)        # 3m USD/TRY forward
options.black76(1121, 1300, 0.58, 0.04, 0.45)  # jet fuel cap, USD/t
```
