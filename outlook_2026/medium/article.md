# The Year Everything Repriced: what 2026 taught us about markets, and what comes next

*A data-first look at the war, the Fed, AI, gold, the dollar and Turkey. Every chart here was built in Python from public data, and the code is on GitHub.*

---

Twelve months ago the consensus trade for 2026 was simple. Rates go down, the dollar goes down, gold goes up, AI goes up. By December, three of those four had flipped.

I spent the last few weeks pulling the year apart with real data: Shiller's 145-year S&P 500 dataset, LBMA gold, EIA oil prices, Fed exchange rates, BLS inflation, and a long list of TCMB and TÜİK releases for Turkey. The full 59-page report (30 pages on global markets, 20 on Turkey) and all the code are in the Markets Lab repo. This post is the short version.

![2026 scoreboard](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_scoreboard.png)

## 1. It was a supply-shock year

On 28 February the US and Israel launched strikes on Iran. Iran never formally closed the Strait of Hormuz. It didn't need to. By late March daily tanker transits had fallen from about 135 to roughly 10, and the IEA called it the largest supply disruption in the history of the oil market.

What made 2026 different from 1990 or 2022 wasn't the size of the spike. It was how long it lasted.

![Three oil shocks](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_oil_shocks.png)

Physical Brent rose 94% in 25 trading days, a bit more than in 1990. But 200 days later it was still 42% above its pre-war price, while the 1990 and 2022 shocks had both fully reversed by then. A two-month spike gets looked through by central banks. A ten-month one feeds into transport, food and wages.

## 2. Oil explains most of the inflation comeback

I ran a simple regression of US CPI on Brent's year-on-year change since 2000. The best fit uses a one-month lag, with a correlation of 0.64, and says every 10% rise in oil adds about 0.27 percentage points to headline CPI.

Brent averaged $69 in 2025 and about $96 in 2026, roughly 40% higher. Plug that in and you get about 1.1pp of extra inflation. Actual US CPI went from 2.7% to 3.7%. Crude model, but the oil effect lines up almost exactly.

That cuts both ways for 2027. If Brent stays in the $80s, base effects drag headline inflation down hard by summer. If Hormuz flares again, the same math pushes it back over 4%.

## 3. The man picked to cut rates hiked twice

Kevin Warsh became Fed chair in May. Plenty of people expected him to deliver the cuts the White House wanted. Instead, with PCE inflation at 3.7%, the Fed hiked in September (the first increase since 2023) and again on 9 December, to 4.00-4.25%. Both votes were unanimous. The new dot plot shows two more hikes in 2027 and a longer-run neutral rate of 3.4%.

The ECB hiked twice. The Bank of Japan took rates to a 31-year high. The only major central bank I track that cut was Turkey's.

And the dollar, which everyone had written off after a 9% fall in 2025, rose about 9% from its January low. Wars and rate hikes are still very good for the greenback.

## 4. US stocks are priced for very little

The S&P 500 hit a record of 7,819 on 6 October. Seven weeks later it was 11.6% lower. Nvidia's CEO resigned on 12 November, Anthropic raised a record $81bn in its IPO on 18 November, and the AI trade had the week from hell.

Here's the part that got lost in the headlines: earnings were great.

![Earnings vs price](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_earnings_price.png)

Trailing earnings grew about 25% between December 2025 and September 2026. Prices rose 12%. The trailing P/E fell from 29 to 26. The market didn't fall out of love with US companies. It just started charging more for money.

Valuations still matter for the long run, though. Shiller's CAPE is 38.3, in the 98th percentile since 1881 and second only to the dot-com peak. I regressed 10-year forward real returns on starting CAPE using every month since 1881:

![CAPE vs forward returns](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_cape_fwd.png)

At today's level the fitted line implies about 0.8% a year after inflation over the next decade. The R² is only 0.25, so don't treat it as a forecast. But every month in history that started with CAPE above 30 delivered between -5.9% and +4.5% real over the following ten years.

Add 2.5% inflation and you get about 3.3% a year nominal for US large caps. A 10-year Treasury yields close to 5%. For the first time in about fifteen years, the plain government bond has the higher expected return in my framework.

## 5. When inflation runs hot, bonds stop hedging stocks

Sorting every month since 1900 by the inflation rate at the time: below 3% inflation, the S&P 500 delivered a positive real return over the next 12 months about three-quarters of the time. Above 4%, it's close to a coin flip.

![Stock-bond correlation](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_stock_bond_corr.png)

The same story shows up in correlations. From 2000 to 2020 stocks and bonds moved in opposite directions, which is why 60/40 worked so well. After the 2022 inflation shock that flipped, and it stayed slightly positive through most of 2026. Only the November sell-off, a growth scare where bonds rallied, pushed it back negative. Whether the hedge comes back depends almost entirely on inflation.

## 6. Gold: the deepest early unwind of the three great peaks

Gold had its best year since 1979 in 2025, closed at a record $5,478 on 29 January 2026, and then fell 35% to a 14-month low in November.

![Gold peaks compared](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/g_gold_peaks.png)

Nine months after the peak, on monthly averages, gold is down 24%. After the 1980 peak it was down 2% at the same point, after 2011 down 10%. Rising real yields and leveraged futures selling did most of the damage.

Two things stop me from calling it a full-blown bust. Central banks bought 321 tonnes in Q3, up 42% on a year earlier, and they bought more as the price fell. That's reserve management, not momentum chasing. And gold's old link to real yields has been broken since 2022: its five-year sensitivity to real yields went from about -4.6 to +1.6.

Still, gold in today's dollars is about 30% above the 1980 peak. Cheaper, not cheap.

## 7. De-dollarisation is a drift, not a run

The dollar's share of global FX reserves was 56.7% in Q2 2026, against roughly 72% in 2001. The direction is clear. The speed isn't dramatic, and quarter-to-quarter moves are mostly currency valuation noise. In the year of the de-dollarisation headline, the dollar rose 6%. The reserve role is slowly eroding toward euros and gold. The funding and safe-haven role isn't.

## 8. Turkey: a programme that survived, at a price

Turkey started 2026 with a 7-year low in CDS, record reserves and the best January for Borsa İstanbul since 2001. Then came the war (Turkey imports about two-thirds of its energy), the global rate shock, and a domestic fund crisis in September that froze 131 funds and hit about 455,000 investors.

![Turkey CPI](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/t_cpi_yoy.png)

Inflation was 30.9% in December 2025 and 30.1% in November 2026. Eleven months, less than a point of progress. The TCMB raised its year-end forecast four times, from 15-21% to 29.5%, and the interim target from 16% to 24%. The hopeful bit: three-month annualised inflation is down to about 24.5%.

The lira path held. USD/TRY rose 19%, but slower than prices, so the lira gained about 5% in real terms. Lira cash at the policy rate returned about 18% in dollar terms this year with no losing month. The bill for that stability: reserves fell $78bn from the January peak, and net reserves excluding swaps hit roughly zero.

For Turkish savers, the traditional hedges failed:

![Turkish saver menu](https://raw.githubusercontent.com/mehmetaligfw-lgtm/Markets_lab/main/outlook_2026/output/charts/t_saver_menu.png)

After 28.9% inflation, dollars lost 7.5% in real terms, euros 14.7%, gram gold 21.6% and BIST 100 25.8%. Lira cash was the only thing that beat inflation. Which is exactly why the money market fund crisis hurt so much: it hit the one product that was working.

## What I'm watching in 2027

My base case (about 50%) is sticky inflation that fades through the year: Brent in the $75-90 range, one more Fed hike rather than two, bonds beating cash, equities roughly flat to modestly up. The bear case (30%) is a second Hormuz shock plus a hyperscaler capex cut, which is the 1970s-style mix where stocks and bonds fall together.

For Turkey my base case is CPI around 23% at end-2027, above the 21% target, a policy rate near 30% and USD/TRY around 60-61. The single number I care most about is January's CPI print. A sub-4% January would be the first real sign that indexation is breaking.

If I had to pick three global indicators: Hormuz tanker transits, US core PCE momentum, and hyperscaler capex guidance. Between them they explain most of what happened in 2026.

---

**Full report (PDF, 59 pages) and code:** [github.com/mehmetaligfw-lgtm/Markets_lab](https://github.com/mehmetaligfw-lgtm/Markets_lab) (folder `outlook_2026`). Everything is reproducible with three commands. If you find a number that's wrong, open an issue and I'll fix it.

*This is an independent research project, not investment advice. Data to 11 December 2026.*
