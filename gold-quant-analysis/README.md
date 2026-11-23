# Gold: 10-Year Quant Analysis

Daily COMEX gold futures (GC=F), Nov 2016 to Nov 2026. Buy-and-hold compared with a 50/200 MA trend rule, 12-1 momentum, 10% vol targeting and trend plus vol targeting. Also covers distribution tests, GARCH volatility, drawdowns and rolling returns.

Write-up: [ARTICLE.md](ARTICLE.md)

![dashboard](gold_quant.png)

## Run

```
pip install -r requirements.txt
python gold_quant.py              # real data via yfinance
python gold_quant.py --synthetic  # offline test
```

Output goes to `gold_out/` (`gold_quant.png`, `summary.csv`).

## Notes

- Signals are lagged one day. Costs are 5 bps per unit of turnover.
- Flat periods earn zero, so the strategies are slightly penalized compared with holding cash in T-bills.
- Not investment advice.
