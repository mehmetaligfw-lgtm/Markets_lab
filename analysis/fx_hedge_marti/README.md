# Marti: TL revenue, USD debt. A hedge proposal

**Question.** Marti earns almost all of its revenue in lira but reports in dollars and carries about $106m of USD convertible debt, with USD capex coming (Tensor autonomous vehicles). How exposed is it, and is hedging worth what it costs?

**Short answer.** A sudden 30% lira move would push one quarter of EBITDA below total financial expense ($3.7m, which includes interest that is added to the notes instead of paid). Cash interest is only about $2.0m a quarter, so it would still be covered, even at 40%. A full forward hedge costs about 31% a year (the TRY/USD rate gap), and since Dec 2023 buying USD forward lost money in 11 of 12 quarters. The cheaper protection is (1) keep a couple of quarters of cash interest in USD, (2) buy a small out of the money USD call as a tail hedge, and (3) hedge USD capex with forwards only once a purchase is firm. The convertible itself is part of the answer: with the share price above the $1.65 conversion price, much of the USD debt may turn into equity.

## Data
| Input | Value | Tag | Source |
|---|---|---|---|
| Quarterly revenue Q1'25 to Q3'26 | $6.0m to $24.7m | S | Marti press releases (Q2'25, Q4'25 derived from H1 and FY totals) |
| Q3'26 adjusted EBITDA | $5.6m | S | Q3'26 release |
| Q3'26 net financial expense | $3.7m | S | Q3'26 coverage (includes PIK interest) |
| Cash interest paid, H1'26 | $4.03m (about $2.0m a quarter) | S | Q2'26 6-K, cash flow statement |
| 2028 convertible notes | 15% (10% cash, 5% PIK), conversion $1.65, carrying $85.8m at 30 Jun 2026 | S | Q2'26 6-K note 11, FY25 20-F |
| April 2029 notes | 12.5% PIK, conversion $2.47, carrying $20.6m | S | Q2'26 6-K note 11 |
| Long term financial liabilities | $105.9m | S | Q3'26 balance sheet |
| Cash | $15.2m (30 Sep); $12.5m at 30 Jun, of which $6.3m in TL time deposits at 38% | S | Q3'26 release, Q2'26 6-K |
| Conversion price | $1.65 | S | 6-K, 20-F |
| USD/TRY | daily | S | Yahoo Finance |
| TCMB policy rate / Fed funds | 36% / 3.75 to 4.00% | S | TCMB, Federal Reserve |
| USD-linked share of costs | 25% (sensitivity 15% and 40%) | A | not disclosed in the 20-F or 6-K; all employees are in Türkiye |
| USD/TRY vol for options | 18% | A | implied vol was quoted near 18% in mid 2026, above 30% in the Q1 sell-off; realised is about 2% |

## Method, step by step
1. **Revenue in TL.** Each quarter's USD revenue times that quarter's average USD/TRY. Q3'26 revenue grew 128% in USD and 168% in TL, so part of the TL growth just offsets the weaker lira.
2. **Shock test.** Take Q3'26 (revenue $24.7m, costs $19.1m). Lira weakens by 10% to 40% overnight, TL revenue and TL costs fall in USD, USD-linked costs do not, no price increase that quarter. Compare EBITDA with total financial expense ($3.7m) and with cash interest (about $2.0m).
3. **Carry backtest.** Roll a 3 month USD/TRY forward from Dec 2023, priced with covered interest parity off the TCMB policy rate and the Fed funds upper bound. Compare what the forward charged with what spot did.
4. **Choices for 12 months of cash interest (about $8.1m).** Do nothing, lock in with 1y forwards (66.5 vs spot 50.9), or buy a USD call struck 15% above the forward (Garman-Kohlhagen).

## Results
* Cover of total financial expense in the shock quarter: 1.5x with no shock, 1.0x at 20%, 0.9x at 30%, 0.7x at 40%.
* Cover of cash interest: 2.8x with no shock, 1.6x at 30%, 1.3x at 40%. With 40% of costs USD-linked instead of 25%, a 30% shock still leaves EBITDA ($2.5m) above cash interest.
* 1y forward premium: 30.8%. The lira has to fall more than that within a year for the forward to beat doing nothing.
* Buying USD 3 months forward since Dec 2023: hit rate 8%, average -4.7% per quarter, worst -8.6%. Even the March 2025 lira shock quarter did not beat the forward premium (7.2% move vs 10.0% premium).
* A USD call struck at 76.5 (15% above the forward) costs about 3.6% of notional with an 18% vol assumption, about $0.3m for a year of cash interest.
* $15.2m of cash is close to two years of cash interest. At 30 June about half of the cash was in TL time deposits earning 38%, so Marti is already collecting the carry on part of it.

## Limitations
* The PIK part of the coupons does not need cash now but grows the USD debt, unless the notes convert.
* Policy rate is a proxy; real NDF points and deposit rates differ.
* The shock test is one quarter only; in practice Marti reprices subscriptions within months.
* Option prices depend heavily on the vol assumption; a dealer quote would be the real test.

Run: `python analysis/fx_hedge_marti/marti_hedge.py`.
