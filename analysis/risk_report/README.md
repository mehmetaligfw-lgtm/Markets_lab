# Risk report: the three-idea book

Positions as in `../trade_ideas/book.csv`. Today's exposures are applied to every daily market move since Dec 2023 (871 days), the TRY leg earns its daily carry, and the gold options are taken at today's delta for daily VaR but fully revalued in the stress tests.

## Numbers
| Measure | 95% | 99% |
|---|---|---|
| Historical 1 day VaR | $21.5k | $38.1k |
| Historical expected shortfall | $31.3k | $43.4k |
| Parametric 1 day VaR | | $30.1k |
| Sum of standalone VaRs | | $49.9k |

**Where the risk sits (99% component VaR):** US 2y 65%, gold 31%, TRY carry 4%.

**Stress tests (today's book):**
| Scenario | P&L |
|---|---|
| 20% overnight lira devaluation (hypothetical) | -$182k |
| Oil spike, Mar 2026 (replay) | -$128k |
| Hawkish Fed +50bp and gold -8% (hypothetical) | -$125k |
| Gold slide, Jun 2026 (replay) | -$87k |
| Fed hike week, Sep 2026 (replay) | -$27k |
| Lira shock, 18 to 21 Mar 2025 (replay) | -$19k |

**Backtest:** 10 breaches of the rolling 250 day 99% VaR in 621 days, against about 6 expected. The model underestimates the tails a bit. Breaches cluster in April and May 2025 and around the 2026 oil and gold moves.

## What I take from it
1. **VaR misses the biggest risk.** The TRY carry is 4% of VaR because USD/TRY barely moves day to day, but it is the largest stress loss. For a managed currency, stress tests matter more than VaR.
2. **Two ideas are one bet.** The 2y and the gold spread both want a less hawkish Fed. Their daily P&L correlation is only +0.17, but in the stress windows they lose together (Mar 2026, the hawkish scenario). If I had to cut one, it would be the gold spread, since it adds less diversification than it looks.
3. **Diversification is real but modest.** 99% VaR of the book ($38k historical) is lower than the sum of standalone VaRs ($50k).

Run after the trade ideas: `python analysis/risk_report/risk_report.py`.
