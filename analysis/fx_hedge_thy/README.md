# Turkish Airlines: a 2027 fuel and FX hedge proposal

**Question.** THY has only 12% of its 2027 jet fuel hedged (vs 50% for 2026) and earns far more EUR than it spends. What would a sensible 2027 hedging programme look like, and what does it buy?

**Short answer.** A layered programme of 30% swaps plus a 20% zero cost collar (cap $1,300/t, floor about $1,000/t) cuts the bad case (95th percentile) 2027 fuel bill from about $16.8bn to $14.0bn and cost at risk by roughly 43%, for no upfront premium. On FX, THY's real problem is not the lira falling but the lira staying strong while TL costs inflate, plus a large net EUR inflow that lost about $0.6bn a year of value as EUR/USD fell 7.6% since the end of 2025.

## Data
| Input | Value | Tag | Source |
|---|---|---|---|
| 9M26 revenue | $21.42bn | S | THY 3Q26 investor presentation |
| 9M26 fuel expense | $6.93bn | S | same |
| 9M26 EBIT | $1.12bn | S | same |
| FY25 fuel expense | $6.07bn | S | FY25 results |
| Fuel hedged | 50% of 2026, 12% of 2027 | S | 3Q26 earnings call |
| 2027 ASK growth | 5% to 6% | S | 3Q26 earnings call |
| 2027 planning prices | $1,000/t and $1,200/t | S | 3Q26 earnings call |
| Revenue by currency | USD 36.6%, EUR 26.4%, USD corr. 16.1%, EUR corr. 10.7%, JPY 8.1% | S | 3Q26 presentation |
| Costs by currency | USD 53.4%, TRY 33.9%, EUR 9.4% | S | 3Q26 presentation |
| Jet fuel price | US Gulf Coast, daily | S | FRED DJFUELUSGULF |
| EUR/USD, USD/TRY | daily | S | Yahoo Finance |
| Gallons per tonne | 330 | A | about 1,250 litres per tonne |
| 2026 capacity growth | 4% | A | THY cut its 10% target, 3Q was +3.2% |
| Fuel efficiency gain | 1% a year | A | new aircraft deliveries |
| 2027 fuel vol | 45% | A | 2024: 29%, 2025: 34%, 2026: 62% realised; CBOE crude oil vol index (OVX) was 44 on 2 Dec 2026, November average 50 |
| Forward curve | flat at today's price | A | no futures data in the snapshot |
| USD / EUR rates | 4% / 2% | A | for discounting and forwards |

## Method, step by step
1. **Run-rate.** 9M26 figures divided by 0.75. Crude (Q4 is seasonally weaker) but transparent.
2. **Currency exposure.** Currency shares times run-rate revenue and costs gives net positions: about +$8.1bn a year in EUR and EUR correlated currencies, about -$9.5bn in TRY and other, roughly flat in USD.
3. **Fuel volume.** I do not know THY's exact tonnes or its into-plane premium, so I convert the FY25 fuel bill into "index tonnes" at the 2025 average Gulf Coast price (about $697/t). This gives about 9.5m index tonnes for 2027. The hedge is on the index, so the basis between Gulf Coast and what THY really pays stays open.
4. **Simulation.** 20,000 lognormal paths of monthly prices for Jan to Dec 2027, starting at today's $1,121/t, no drift, 45% vol. The 2027 bill is the average price times index tonnes.
5. **Strategies.** Unhedged; current 12% swaps; proposal (30% swaps at today's price, 20% collar); 50% caps at $1,300/t paid upfront. Options priced with Black-76 at the average fixing date.
6. **FX.** EUR/USD move since Dec 2025 applied to the net EUR inflow. Rolling 3 month USD/TRY forwards since Dec 2023 to see who pays the carry.

## Results
| Strategy | Mean bill | Median | 95th pct | Cost at risk (p95 minus median) |
|---|---|---|---|---|
| Unhedged | $10.64bn | $10.12bn | $16.77bn | $6.65bn |
| Current 12% swaps | $10.64bn | $10.18bn | $16.03bn | $5.85bn |
| **30% swaps + 20% collar** | $10.63bn | $10.27bn | **$14.03bn** | **$3.76bn** |
| 50% caps at $1,300 | $10.71bn | $10.55bn | $14.97bn | $4.42bn |

* Every $100/t on the index moves the 2027 bill by about $0.95bn.
* If 2027 is as volatile as 2026 (62% vol), the 95th percentile is $19.7bn unhedged vs $15.5bn with the proposal.
* Selling USD forward against TRY costs (the hedge that fits THY's TL cost base) made money in 11 of 12 quarters since Dec 2023, about 4.7% per quarter, because the forward premium was always bigger than the actual depreciation.

## Limitations
* Lognormal with no mean reversion overstates the right tail for oil.
* Flat forward: after a spike the real curve is usually backwardated, which would make swaps look better than shown here.
* Index tonnes ignore the jet fuel crack spread versus Brent and THY's actual purchase mix.
* Run-rate annualisation ignores seasonality. This is a framework, not a forecast of THY's results.

Run: `python analysis/fx_hedge_thy/thy_hedge.py` (outputs in `charts/`, `summary.csv`, `strategies.csv`).
