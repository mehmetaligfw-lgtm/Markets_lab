# Work log: library, hedge studies, trade ideas, risk report

Started 2 December 2026. Notes written as I went, so I can explain every number in an interview.

## 0. Plan and choices
* Scope: the `marketslab` library (bonds, curves, FX, options, risk), two FX hedge studies (THY and Marti, chosen because they sit on opposite sides of the lira), three trade ideas and a risk report on them. BIST valuation and the 2027 outlook are left for later.
* GitHub holds the code, data and charts. The long write-ups go to Medium and link back here.
* Everything in English. Inputs tagged [S] sourced or [A] assumed in every README.

## 1. Data
* Pulled daily data from 1 Dec 2023: FRED (US 2y, EUR/USD, Brent, Gulf Coast jet fuel) and Yahoo Finance (USD/TRY, EUR/TRY, EUR/USD, gold futures, THYAO, MRT, BIST 100, US 3m bill).
* Built `data/policy_rates.csv` by hand from TCMB and Fed decisions (TCMB 36% after 22 Oct 2026; Fed 3.75 to 4.00% after the September 2026 hike).
* First look at the data already gave the story: jet fuel more than doubled in 2026 with the Middle East conflict, gold fell about 31% from its January 2026 peak, the US 2y went from 3.38% to 4.74%, USD/TRY rose 76% in three years.

## 2. Library
* `fixed_income.py`: price, yield (Brent root finder), Macaulay and modified duration, convexity, DV01.
* `curves.py`: bootstrapping a zero curve, forward rates, and a rough "what does the 2y imply for policy" helper.
* `fx.py`: covered interest parity forwards, carry return, breakeven depreciation, a rolling forward hedge backtest.
* `options.py`: one generalised Black-Scholes function used three ways (Black-Scholes, Black-76 for fuel and gold, Garman-Kohlhagen for FX), greeks by finite differences, implied vol, zero cost collar strike.
* `risk.py`: historical and parametric VaR, expected shortfall, component VaR, stress tests, a VaR breach count, lognormal simulation.
* 28 tests. The checks I trust most are the textbook ones: Hull's bootstrap table (zero rates 10.127% to 10.808%), Hull's Black-Scholes example (call 4.76, put 0.81), a Fabozzi duration example, put-call parity for FX and Black-76.
* **Mistake caught:** my first carry backtest test assumed spot rose slower than the forward premium, but I had set it to rise faster. The test failed, which is what tests are for. Fixed the test data, not the code.

## 3. THY hedge
* Rebuilt the currency mix from the 3Q26 presentation. THY is net long EUR (about $8bn a year) and net short TRY (about $9.5bn of lira costs).
* Converted the fuel bill into "index tonnes" at the 2025 Gulf Coast average, because I do not know THY's real tonnes or premium.
* **Mistake caught 1:** I first used the last 12 months of realised vol (64%). It is a war year, and it made the 95th percentile fuel bill $28bn, which nobody would believe. Looked at vol by year (29%, 34%, 62%) and used 45% as an explicit assumption, with the 62% case reported as a sensitivity.
* **Mistake caught 2:** my simulation took months 13 to 25 from today, which is 2028, not 2027. Today is December 2026, so 2027 is months 1 to 12. Fixed it; the numbers came down to sensible levels.
* Result: 30% swaps + 20% zero cost collar takes the 95th percentile from $16.8bn to $14.0bn.

## 4. Marti hedge
* Quarterly revenue from press releases, converted to TL with each quarter's average USD/TRY.
* Shock test on Q3'26: cover goes from 1.5x to 0.9x at a 30% lira shock.
* I first also drew a "half pass-through" case. It showed EBITDA going up after a shock (because lira costs fall in USD straight away while revenue only falls half), which is technically right but confusing. Dropped it and kept the worst case, explained in words.
* Rolling 3m USD/TRY forwards: buying USD forward lost in 11 of 12 quarters. The March 2025 shock quarter still did not beat the forward premium.
* USD/TRY realised vol is about 2%, which would make options look free. Used 15% as an assumption and said so.

## 5. Trade ideas
* Sized each idea to lose about $50k at its stop, so the risk report compares like with like.
* **Mistake caught 3:** the 2y coupon was rounded with the wrong scale and came out as 0%. Fixed to the nearest 1/8%.
* **Mistake caught 4:** the TRY stop was measured at expiry, so even the stop showed a profit (the forward premium is bigger than the 6% stop). A stop is hit on a mark to market basis, so I now measure it one week after entry: -$51k.
* Gold: a regression of weekly gold returns on 2y changes and EUR/USD explains about 7%. I did not dress that up; the idea is a small defined risk bet, not a model call.

## 6. Risk report
* Historical VaR on 871 days, parametric VaR, component VaR, six stress tests, rolling VaR backtest.
* **Mistake caught 5:** the stress test first used the gold option delta, so a 12% gold fall showed a loss bigger than the premium paid. Switched to full revaluation with Black-76.
* Main takeaway: the TRY leg is 4% of VaR but the biggest stress loss. Second takeaway: the 2y and gold ideas are the same "less hawkish Fed" bet.

## 7. Charts
* One shared style in `marketslab/plotting.py`. Turned off matplotlib's maths parsing because dollar signs in titles were being read as formulas.
* Checked every chart by eye for overlapping labels.

## 8. Checking the assumptions against filings and the market (2 Dec, after the first PR)
* **Fuel vol (45%):** compared with the CBOE crude oil volatility index. OVX was 44 on 2 December and averaged 50 in November, so 45% is close to what the options market prices. Kept it.
* **USD/TRY vol (15%):** market commentary in mid 2026 put USD/TRY implied vol near 18%, after peaks above 30% in the Q1 sell-off. Raised the assumption to 18%. The tail option now costs about 3.6% of notional instead of 2.6%.
* **Marti interest (the important one):** I had treated the $3.7m quarterly net financial expense as if it were cash. The Q2'26 6-K and the FY25 20-F show the 2028 notes pay 15% as 10% cash plus 5% PIK, and the April 2029 notes are 12.5% PIK. Interest actually paid in H1'26 was $4.03m, about $2.0m a quarter. So a 30% lira shock breaks cover of total financial expense but not of cash interest. Rewrote the conclusion and the chart.
* **Marti cash:** at 30 June about half of the $12.5m cash was in TL time deposits at 38%. My first draft said the cash "could" be held in USD as a natural hedge; it is partly in TL already, earning the carry.
* **USD-linked cost share (25%):** neither the 20-F nor the 6-K splits costs by currency (all employees are in Türkiye, so payroll is TL). Kept 25% as an assumption and added 15% and 40% as a sensitivity. The conclusion holds at 40%.

## Next
* Flash note templates for TÜFE (3 Dec), FOMC (9 Dec) and PPK (10 Dec).
* Weekly "week ahead" note.
* BIST valuation and 2027 outlook.
