# Three trade ideas (2 Dec 2026)

Each idea risks about $50k at its stop, so they can sit in one book (see `../risk_report`). Prices are the closes in `data/raw` on or before 2 Dec 2026. These are learning exercises, not investment advice.

| | Long US 2y | Long TRY carry | Gold call spread |
|---|---|---|---|
| Instrument | UST 2y, 4.75% coupon | Sell USD/TRY 3m forward (NDF) | Buy 3,700 / sell 4,100 calls, 3m |
| Size | $10m face (DV01 about $1,890) | $1m | 450 oz |
| Entry | 4.74% | spot 50.86, fwd 54.88 | gold 3,655, cost $112/oz |
| Target | 4.39% | makes money below 54.88 at expiry | 4,100 or higher |
| Stop | 4.99% | spot above 53.91 (+6%) at any time | premium is the stop |
| P&L at target | +$66k | +$30k if USD/TRY keeps its recent pace | +$130k |
| P&L at stop | -$47k | -$51k | -$50k |
| 3m carry | +$20k | +$80k if spot unchanged | none |

## 1. Long US 2y into the 9 December FOMC
* The Fed hiked in September 2026 to 3.75 to 4.00% and held in October with two members voting to hike again.
* The 2y is about 86bp above the middle of the funds range. A rough read (2y as the average expected policy rate, linear path, no term premium) has policy near 5.6% in two years, which is about seven more hikes. That looks like a lot.
* The trade wins if the Fed hikes once and signals a pause, or just sounds less hawkish than priced. It loses if inflation data keeps surprising up. The 3m bill at 4.21% says a December hike is already priced, so a hike alone should not hurt much.

## 2. Long TRY carry for 3 months
* TCMB is at 36%, the Fed at 4%. A 3m forward sells USD at 54.88, 7.9% above spot.
* Since Dec 2023 USD/TRY rose 76%, but the forward always priced more than that: rolled every quarter, the carry made money in 11 of 12 quarters, about 4.7% per quarter.
* The risk is a jump, not a drift. A 20% overnight devaluation would cost about $166k marked to market. Daily volatility (about 2% a year) makes this look safe in VaR, which is exactly why the risk report also runs stress tests.
* 10 December PPK: a 100bp cut would trim the carry only a little; the real risk is a policy surprise.

## 3. Gold 3m call spread
* Gold fell 31% from its January 2026 peak while the 2y rose more than 130bp. A simple weekly regression on 2y yield changes and EUR/USD explains only about 7% of gold's moves, so most of the fall looks like positioning unwinding after a very steep run, not rates.
* Gold is back below its September 2025 level. A call spread keeps the bet small and defined: the most it can lose is the $50k premium.
* Same direction as idea 1: both like a less hawkish Fed. The risk report checks how much that matters.

Run: `python analysis/trade_ideas/trade_ideas.py` (writes `book.csv`, used by the risk report).
