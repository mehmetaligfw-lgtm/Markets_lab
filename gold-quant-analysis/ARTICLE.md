# Ten Years of Gold, and Why My Trend Rules Lost to Doing Nothing

*Notes from a weekend backtest: buy-and-hold vs. trend, momentum and volatility targeting on gold futures, Nov 2016 to Nov 2026.*

Gold has been the asset everyone wanted to talk about this year. It ran from roughly $1,200 an ounce in late 2016 to somewhere above $5,000 at the start of 2026, then gave back about a third of that in a few months. I wanted to know two things. First, what that ride actually looked like statistically, beyond the headlines. Second, whether the simple systematic rules people always recommend for commodities (trend filters, momentum, vol targeting) would have made the experience better.

Short answer: they made it calmer, not richer. One of them, volatility targeting, did come out ahead on a risk-adjusted basis. The longer answer is more interesting.

## Setup

I used daily closes of COMEX gold futures (GC=F) from Yahoo Finance, ten years back from today, and wrote everything in Python with pandas, scipy and the `arch` package. The code is on my GitHub, linked at the end.

Four rules were tested against plain buy-and-hold:

1. **50/200-day moving average.** Long when the 50-day is above the 200-day, flat otherwise.
2. **12-1 time-series momentum.** Long if the 12-month return, skipping the most recent month, is positive.
3. **Volatility targeting at 10%.** Always long, but position size is 10% divided by trailing 20-day realized vol, capped at 2x.
4. **Trend plus vol targeting.** Rule 1, sized by rule 3.

Every signal is lagged by one day so nothing trades on information it couldn't have had. I charged 5 bps per unit of turnover. When a strategy is flat it earns zero, which is a little unfair to it (in reality that cash would sit in T-bills), and I come back to that below.

![Gold quant dashboard](gold_quant.png)

## What the price actually did

The top-left panel is the whole story in one line. Gold drifted sideways for about three years, broke out in 2019, rallied hard into the 2020 COVID spike, then went nowhere for almost three more years. From late 2023 it just kept going, and 2025 alone was up something like 64%.

That shape matters for everything that follows. A trend-follower makes money on long, clean moves and loses on chop. Gold gave it a lot of chop (2017–2018, 2021–2023) and then one huge clean move that buy-and-hold also captured, without the whipsaw costs.

The yearly bars make the asymmetry obvious. Most years are small, a few are enormous. Roughly 2019, 2020, 2024 and 2025 did most of the work. If you were out of the market for any meaningful part of those years, you paid for it.

## Fat tails, and they lean left

Daily returns are clearly not normal. Skew is −0.58 and excess kurtosis is 7.3, so the distribution is peaked in the middle, fat in the tails and leans left. You can see it in the histogram against the red normal curve, and in the QQ-plot, which bends away from the line at both ends and harder on the left. The worst day in the sample is a drop of around 11%, which under a normal model with gold's typical daily vol basically shouldn't happen in the lifetime of the universe.

The practical takeaway is that a normal-distribution VaR would have understated gold's downside. The historical 95% one-day VaR is −1.7%, but the average loss on days beyond that cutoff is −2.6%. The volatility panel shows where the fat tails come from: realized vol sat around 10–15% for most of the decade, jumped to the mid-40s in March 2020, and spiked to roughly 55% in early 2026. The GARCH(1,1) estimate tracks those spikes closely and decays back slowly, the usual volatility clustering story. Calm days follow calm days, wild days follow wild days.

## The strategies

Buy-and-hold returned about 11.5% a year with 17.2% volatility, a Sharpe of 0.55 (using a 2% risk-free rate) and a total gain of 195%, so roughly 2.95x. None of the rules beat that on total return. Momentum finished at 2.34x, vol targeting at 2.30x, the MA trend rule at 2.19x and trend plus vol last at 1.77x.

Risk-adjusted, the picture changes. Vol targeting earned 8.8% a year on just 11.2% vol, for a Sharpe of 0.60 and a Sortino of 0.81. It's the only rule that beat buy-and-hold on Sharpe, Sortino and Calmar. The drawdown panel shows where that comes from:

- Buy-and-hold is sitting at its worst drawdown of the decade right now, −33.9% from the 2026 peak.
- The 50/200 trend rule had its own bad patch in 2022–2023 because it kept getting chopped in and out, and its max drawdown was still −29.3%. It did go flat partway through this year's sell-off, which is why its line goes horizontal at the end.
- Vol targeting was the smoothest the whole way through. It cut size automatically when vol spiked in 2020 and again in 2026, and its worst drawdown was −18.3%, a bit over half of buy-and-hold's.

So the honest summary: none of these rules beat buy-and-hold on total return over this decade. Trend and momentum didn't win on a risk-adjusted basis either, with Sharpe ratios of 0.41 and 0.44. Vol targeting did. Lever it up to gold's 17% vol and, on paper, it would have edged out buy-and-hold on returns too, before financing costs. Whether any of this is worth it depends on whether you're measured on returns or on returns per unit of pain.

## Why trend following underperformed here

My read is that it's mostly about the path. Moving-average rules are late by construction. They get out after a fall has started and get back in after a rally has started. In a market that alternates between multi-year ranges and sudden vertical moves, you pay that lag twice, and the whipsaws in the flat years add up.

Two things I'd flag before anyone takes the results too literally:

**Idle cash.** Flat periods earn zero in this backtest. With US short rates around 4–5% for a good chunk of 2023–2026, crediting T-bill yield to idle cash would close part of the gap, especially for the trend rule.

**One asset, one decade.** Trend and momentum are usually run across dozens of markets, where diversification smooths out exactly this kind of single-asset path dependence. A rule losing on gold alone over ten years doesn't say much about the rule in a portfolio.

## What I'd do next

- Credit the risk-free rate on flat periods and re-run.
- Test the same rules on gold priced in other currencies. In TRY terms, for example, the picture changes a lot because currency depreciation shows up as gold "returns".
- Use a regime filter (real rates, dollar index) instead of pure price trend and see if it gets out earlier.
- Do proper walk-forward parameter selection instead of using textbook lookbacks.

If you've run something similar, especially across a broader commodity set, I'd like to compare notes.

*Code and charts: https://github.com/mehmetaligfw-lgtm/Markets_lab/tree/main/gold-quant-analysis*

*This is a personal research exercise, not investment advice.*
