"""Global Markets section. Numbers come from output/metrics.json and output/tables
(produced by src/run_all.py) or from the sourced points in data/curated."""
from build_helpers import divider, T

PAGES = [
    divider("01", "Global Markets",
            "A war that shut the world's most important oil chokepoint, a new Fed chair who ended up hiking, "
            "the biggest IPO in history, the biggest gold crash in decades and an AI trade that finally got asked for receipts. "
            "Here is what happened, what the data says about it, and what we think comes next.",
            toc="Global Markets"),

    # ------------------------------------------------------------------ 1
    dict(tag="The year in one chart", toc="2026 in one chart",
         title="Oil won. Almost everything else got a bruise.",
         dek="If you only look at one page, make it this one. Twelve months ago the consensus trade was lower rates, "
             "a weaker dollar, higher gold and more AI. By December, three of those four had flipped.",
         blocks=[
             ("img", "g_scoreboard"),
             ("cols", [
                 "The scoreboard is a strange mix. The S&P 500 is up a modest 3.2% for the year, which sounds boring until you remember "
                 "it was up more than 14% in early October and then gave back almost everything in a seven-session AI sell-off. Japan "
                 "(+18.4%), Canada (+11.3%) and the UK (+10.5%) did better, mostly because they are full of banks, miners and energy "
                 "companies rather than chip designers.",
                 "Physical Brent is the outlier at the top. The EIA spot series we use is up about 65% on the year, and it traded far above "
                 "the futures curve for most of the war because cargoes that could actually be delivered were scarce. At the bottom sit "
                 "the things that had the best 2025: Bitcoin (-32%), gold (-12% after a 35% peak-to-trough fall) and, for Turkish "
                 "investors, BIST 100 in dollar terms (-19.7%).",
                 "The dollar deserves a mention. Our equal-weight index against six majors fell 9% in 2025 and everybody wrote the "
                 "obituary. It is up 6.1% in 2026 and roughly 9% from its late-January low. Wars and rate hikes are still very good for the "
                 "greenback, de-dollarisation headlines notwithstanding.",
             ]),
             ("box", "What it means", [
                 "2026 was a <b>supply shock year</b>, not a demand boom. That is why inflation, yields and the dollar rose together while risk assets struggled.",
                 "The assets that were priced for perfection in January (gold, crypto, AI leaders) took the biggest hits once real rates moved up.",
             ]),
         ]),

    # ------------------------------------------------------------------ 2
    dict(tag="Timeline", toc="What happened, month by month",
         title="Twelve months, five regime changes",
         dek="Markets did not have one story in 2026. They had five, and each one arrived before the previous one had finished.",
         blocks=[
             ("table", lambda: T([
                 ["Jan", "Gold record close of $5,478 (29 Jan), then silver's record 26% intraday fall (30 Jan). BIST 100 has its best 12-session start since 2001. TCMB cuts to 37%.", "Late-cycle euphoria"],
                 ["Feb", "Precious metals keep falling in early February. US and Israel strike Iran (28 Feb) and Iran moves to close the Strait of Hormuz.", "Shock"],
                 ["Mar", "Tanker transits collapse from ~135 a day to about 10. Brent futures close at $118 on 31 Mar. TCMB pauses easing, keeps the 40% overnight lending rate.", "Supply shock"],
                 ["Apr", "Physical Brent peaks at $138 (7 Apr). Turkey's 5y CDS hits 311bp. US CPI starts to reaccelerate.", "Inflation scare"],
                 ["May", "Kevin Warsh sworn in as Fed chair (22 May). Anthropic raises $65bn at a $965bn valuation.", "New Fed"],
                 ["Jun", "Deal hopes push oil and CDS lower. ECB hikes to 2.25%. SpaceX lists in a $75bn IPO.", "Relief"],
                 ["Aug-Sep", "Warsh signals hikes at Jackson Hole. ECB (10 Sep), Fed (16 Sep) and BoJ (18 Sep) all hike. US 10y tops 5%. Turkish fund crisis (15-17 Sep).", "Global tightening"],
                 ["Oct", "S&P 500 record close of 7,819 (6 Oct). US 10y peaks near 5.37%, highest since 2002. TCMB cuts to 36%.", "Peak"],
                 ["Nov", "Jensen Huang resigns as Nvidia CEO (12 Nov). Anthropic's $81bn IPO (18 Nov). S&P 500 enters correction (20 Nov). Gold hits a 14-month low. Brent falls ~20% on the month.", "AI reckoning"],
                 ["Dec", "Fed hikes again to 4.00-4.25% (9 Dec) and pencils in two more for 2027. TCMB holds at 36%. US House votes to curb the Iran war; Brent drops below $85.", "Repricing 2027"],
             ], ["Month", "What happened", "Regime"])),
             ("p", "The pattern we keep coming back to: every time markets priced a resolution (June, the first half of August, early "
                   "December), the war or the inflation data pushed back. That kept term premia high and made 2026 the first year since "
                   "2022 where bonds and stocks fell together for long stretches."),
             ("box", "Reading guide", [
                 "Sections 2 to 4 cover the macro engine: inflation, central banks and the dollar.",
                 "Sections 5 and 6 cover geopolitics and oil, then equities and the AI cycle.",
                 "Sections 7 and 8 cover gold and the de-dollarisation debate, then our 2027 scenarios and 10-year assumptions.",
             ]),
         ]),

    # ------------------------------------------------------------------ 3
    dict(tag="Macro · Inflation", toc="Inflation came back",
         title="Inflation came back, and the bond market noticed",
         dek="US CPI went from 2.7% in December 2025 to 3.7% in November 2026, with a 4.2% peak in between. "
             "The 10-year yield followed it up to levels last seen in 2002.",
         blocks=[
             ("img", "g_cpi_10y_real"),
             ("cols", [
                 "We built this chart straight from the BLS CPI-U index and the Fed's H.15 10-year series. Two things stand out. First, "
                 "headline inflation turned up in March, right after the war started, and peaked at 4.2% in May before settling "
                 "around 3.7%. Second, the real 10-year yield (nominal yield minus trailing CPI) stayed positive the whole time, ending "
                 "near 1.3%. In 2022 real yields were deeply negative. That difference matters for everything that follows, from gold to "
                 "equity valuations.",
                 "The 10-year averaged 4.97% in November. Daily data shows it peaking near 5.37% in October, its highest since 2002, "
                 "before slipping to 4.92% after the December hike. The curve flattened hard: by early December the 2s10s spread was "
                 "just 21bp because the front end did the moving.",
                 "Labour data has turned softer without breaking. November payrolls fell by 6,000 and earlier months were revised down, "
                 "yet unemployment dropped to 4.0% because participation slipped to 61.8%. Lower immigration means the economy needs "
                 "fewer new jobs to keep unemployment steady, which is one reason the Fed is comfortable hiking into weak payroll prints.",
             ]),
             ("box", "Our take", [
                 "Headline inflation is an <b>oil story</b>; core PCE at 3.3% is the part that worries the Fed. The SEP still has core at 2.7% at the end of 2027, above target for a seventh year.",
                 "Positive real yields are back as a constraint. Anything that only works with free money (long-duration growth, gold-as-momentum, crypto) had a hard year, and that is not a coincidence.",
             ]),
         ]),

    # ------------------------------------------------------------------ 4
    dict(tag="Macro · Oil pass-through", toc="How much oil explains",
         title="How much of the inflation spike was oil? Most of it.",
         dek="A simple regression of US CPI on Brent's year-on-year change since 2000 does a surprisingly good job of explaining 2026.",
         blocks=[
             ("img", "g_oil_cpi"),
             ("cols", [
                 "We regressed monthly US CPI inflation on the year-on-year change in Brent, testing lags from zero to six months. The best "
                 "fit is a one-month lag, with a correlation of 0.64 over 2000 to 2026. The slope says every 10% rise in Brent adds about "
                 "0.27 percentage points to headline CPI.",
                 "Now plug in 2026. Brent spot averaged $69.1 in 2025 and $96.5 so far in 2026, a 40% jump. Multiply by the slope and you "
                 "get roughly 1.1pp of extra inflation. Actual CPI went from 2.7% to 3.7%, a rise of 1.0pp. The model is crude, it ignores "
                 "tariffs, shelter and wages, but the size of the oil effect lines up almost exactly with what happened.",
                 "This matters for 2027 because it cuts both ways. If Brent stays around the mid-$80s where futures traded after the House "
                 "vote, base effects alone pull headline inflation down sharply from the spring. If Hormuz flares up again, the same "
                 "arithmetic pushes it back above 4%.",
             ]),
             ("html", "<div class='box orange'><h3>Rule of thumb from our model</h3><ul>"
                      "<li>+10% Brent y/y ≈ +0.27pp on US headline CPI one month later.</li>"
                      "<li>The 2026 oil shock explains roughly 1pp of the 1pp rise in US CPI.</li>"
                      "<li>Code: <code>src/analysis/a1_macro.py</code>, output table <code>oil_cpi_passthrough.csv</code>.</li></ul></div>"),
         ]),

    # ------------------------------------------------------------------ 5
    dict(tag="Central banks", toc="The Fed: from cuts to hikes",
         title="The Fed went from cutting to hiking in nine months",
         dek="The man picked to lower rates raised them twice. The December dot plot says two more hikes are coming in 2027.",
         blocks=[
             ("img", "g_fed_path"),
             ("cols", [
                 "The Fed started 2026 at 3.50-3.75% after three cuts in late 2025, and markets priced two more cuts for the year. Kevin "
                 "Warsh was nominated in January and sworn in on 22 May. Plenty of people assumed he would deliver the cuts the White "
                 "House wanted. Instead, with PCE inflation running at 3.7% by July, he used Jackson Hole to tell markets the committee had "
                 "\"work to do\" and hiked on 16 September, the first increase since July 2023. A second hike followed on 9 December, "
                 "taking the range to 4.00-4.25%. Both votes were unanimous.",
                 "The December projections are hawkish. The median sees two more hikes in 2027, and 8 of the 18 participants want three. "
                 "Core PCE for 2027 was revised up to 2.7%, growth for 2026 up to 2.9%, and the longer-run neutral rate moved up to 3.4%. "
                 "That last number is the quiet headline: the Fed now thinks the resting point for rates is almost a full point above the "
                 "pre-2020 world.",
             ]),
             ("box", "What we think the market is missing", [
                 "Futures price 2 to 3 hikes in 2027, roughly the dots. We think <b>one</b> is more likely if oil stays below $90, because base effects will do a lot of the work by mid-year.",
                 "The risk is the other way if the labour market keeps shrinking supply (immigration) rather than demand. Then wages hold up and the Fed keeps going.",
             ]),
         ]),

    # ------------------------------------------------------------------ 6
    dict(tag="Central banks", toc="Everyone hiked (except Ankara)",
         title="A synchronised tightening cycle nobody planned for",
         dek="In September the ECB, the Fed and the Bank of Japan all hiked within eight days. Turkey went the other way.",
         blocks=[
             ("table", lambda: T([
                 ["Federal Reserve", "3.50-3.75%", "4.00-4.25%", "+50bp", "Hiked Sep and Dec; median sees two more in 2027"],
                 ["ECB (deposit)", "2.00%", "2.50%", "+50bp", "Hiked June and September as energy inflation hit 14.2%"],
                 ["Bank of Japan", "0.75%", "1.25%", "+50bp", "Highest policy rate in 31 years; two dissents"],
                 ["Bank of England", "3.75%", "3.75%", "0", "On hold all year with three votes for a hike in July"],
                 ["TCMB (1-week repo)", "38.0%", "36.0%", "-200bp", "Cut in January and October, paused through the war months"],
             ], ["Central bank", "End 2025", "Now", "Change", "Comment"], num=("End 2025", "Now", "Change"))),
             ("cols", [
                 "The ECB was first to move, hiking in June and again on 10 September. Lagarde framed both as insurance against second-round "
                 "effects with energy inflation in the euro area at 14.2%. The deposit rate is now 2.50%, the top of the ECB's own neutral "
                 "range. Markets price one more step by spring.",
                 "The Bank of Japan's move to 1.25% on 18 September is the one we would watch most closely. With USD/JPY around 160 "
                 "in early December and Japanese yields rising, the yen carry trade that financed a lot of global risk-taking is "
                 "getting more expensive to run. It does not need to unwind fast to matter; it just needs to stop growing.",
                 "Turkey's central bank is the exception, and Part 2 explains why. Short version: it cut 100bp in January, paused when the "
                 "war hit, cut another 100bp in October and held in December. In a world of rising real rates that is a bold choice, and "
                 "local bonds are pricing it accordingly.",
             ]),
             ("box", "Why it matters for portfolios", [
                 "Rate differentials, not growth, drove most FX moves in 2026. The dollar rose on days the 2-year yield rose and barely moved otherwise.",
                 "When several big central banks tighten at once, global liquidity shrinks. That showed up in the most speculative corners first: crypto (-32%) and gold futures positioning.",
             ]),
         ]),

    # ------------------------------------------------------------------ 7
    dict(tag="FX", toc="The dollar's comeback",
         title="The dollar's obituary was premature",
         dek="After its worst year since 2003, the greenback rallied 9% from its January low. Wars and rate hikes still work.",
         blocks=[
             ("img", "g_dollar"),
             ("cols", [
                 "We built our own dollar index from the Fed's H.10 daily rates: an equal-weighted basket against the euro, yen, pound, "
                 "Swiss franc, Canadian dollar and Swedish krona, indexed to January 2020. It fell 9.0% in 2025, in line with the DXY, "
                 "on tariff chaos and worries about Fed independence.",
                 "The low came on 29 January 2026, a month before the war. Since then it has gained about 9%. Two forces did the work. "
                 "First, a safe-haven bid in March and April when oil spiked. Second, and more durably, rate differentials: from the "
                 "January low to early October the US 2-year yield rose 1.3pp and the dollar followed. The yen was the weakest major, "
                 "trading near 160 per dollar in December despite the BoJ hike.",
                 "This is worth holding next to the de-dollarisation story in section 8. Central banks are diversifying their reserves at "
                 "the margin. But in a crisis, the world still runs to dollars, and in a hiking cycle it still pays you to hold them.",
             ]),
             ("box", "2027 view", [
                 "We expect the dollar to <b>peak in the first half</b> as US inflation falls faster than Europe's (energy base effects) and the Fed delivers fewer hikes than priced.",
                 "Biggest risk to that view: a second Hormuz shock, which would send the dollar and oil up together again.",
             ]),
         ]),

    # ------------------------------------------------------------------ 8
    dict(tag="Geopolitics · Oil", toc="Hormuz: the largest oil shock on record",
         title="Hormuz: the largest supply disruption the oil market has seen",
         dek="On 28 February the US and Israel launched strikes on Iran. Within days, tanker traffic through the Strait of Hormuz fell by more than 90%.",
         blocks=[
             ("img", "g_brent_2026"),
             ("cols", [
                 "Before the war, roughly 20 million barrels a day of crude and products moved through Hormuz, about a fifth of global "
                 "oil and LNG trade. Iran did not need to formally close the strait; it only needed to make insurers and shipowners afraid. "
                 "By late March daily transits had dropped from an average of 135 to around 10, and more than 20 ships had been hit. "
                 "The IEA called it the largest supply disruption in the history of the oil market, with peak supply losses of about "
                 "12 mb/d, more than double the 1979 revolution.",
                 "Prices moved in waves rather than one spike. Physical Brent (EIA spot) jumped from $71 the day before the strikes to $138 "
                 "on 7 April. It then halved by June on talk of a deal, rallied back above $120 in September and October as the "
                 "naval standoff dragged on, and fell sharply again in November. Futures were calmer: front-month Brent closed at $118 on "
                 "31 March and was around $84 by 11 December after the US House voted to curb the war.",
                 "Six months in, Hormuz had not recovered even a quarter of its pre-war flow. Gulf producers kept exporting through "
                 "pipelines to the Red Sea and Fujairah at much higher cost, and the US eased sanctions on Russian oil to add supply.",
             ]),
         ]),

    # ------------------------------------------------------------------ 9
    dict(tag="Geopolitics · Oil", toc="Three oil shocks compared",
         title="Same opening move as 1990. Very different second act.",
         dek="We lined up the three big modern oil shocks on the same clock. 2026 rose like 1990 but refused to come back down.",
         blocks=[
             ("img", "g_oil_shocks"),
             ("table", lambda: T([
                 ["Iraq invades Kuwait (Aug 1990)", "$22.2", "$41.4", "+86%", "40", "-14%"],
                 ["Russia invades Ukraine (Feb 2022)", "$101.3", "$133.2", "+31%", "8", "-25%"],
                 ["Iran war / Hormuz (Feb 2026)", "$71.3", "$138.2", "+94%", "25", "+42%"],
             ], ["Shock", "Pre-shock", "Peak", "Peak gain", "Days to peak", "After 200 days"],
                 num=("Pre-shock", "Peak", "Peak gain", "Days to peak", "After 200 days"))),
             ("cols", [
                 "In 1990 and 2022 the shock was about fear of losing supply, and when the supply kept flowing prices gave everything "
                 "back within six months. In 2026 the supply actually disappeared. Two hundred trading days after the first strike, "
                 "physical Brent was still 42% above its pre-war level, while the 1990 and 2022 episodes were 14% and 25% below.",
                 "That persistence is what turned an oil spike into a monetary policy event. A two-month spike gets looked through. "
                 "A ten-month one feeds into transport, food and wages, which is exactly what pushed the Fed, ECB and BoJ to hike in "
                 "September.",
             ]),
             ("box", "Geopolitical risk map for 2027", [
                 "<b>Iran / Hormuz</b> (high impact, medium probability of re-escalation): the single biggest swing factor for inflation, rates and EM. A durable deal is the bull case for almost every asset in this report.",
                 "<b>Russia / Ukraine</b> (medium impact): the war is in its fifth year; Europe's rearmament spending is now structural and supportive for defence and industrial names.",
                 "<b>US / China</b> (low near-term, high long-term): managed rivalry. Chip export controls and critical minerals are the channels to watch.",
                 "<b>US domestic politics</b>: Fed independence questions and fiscal deficits keep a floor under term premia.",
             ]),
         ]),

    # ------------------------------------------------------------------ 10
    dict(tag="Volatility", toc="Volatility: calm average, violent bursts",
         title="Volatility: a calm average hiding three violent bursts",
         dek="The median VIX in 2026 (17.7) was barely higher than in 2025 (17.2). The distribution is what changed.",
         blocks=[
             ("img", "g_vix"),
             ("cols", [
                 "If you only looked at averages you would think 2026 was a quiet year. The VIX closed above 20 on just 24% of trading "
                 "days. But the spikes were sharp and tied to specific events: the war in March, the August-September rate scare and the "
                 "November AI sell-off, when the VIX closed at 35.9 on 20 November, its high for the year.",
                 "The November episode is the interesting one. It was not a macro shock. It was a crowded-positioning event: Nvidia's CEO "
                 "resigned on 12 November, Anthropic listed on 19 November, and the next day the S&P 500 fell 3.7% for its seventh "
                 "straight loss. BNP Paribas called it panic selling. With AI stocks responsible for roughly two-thirds of S&P 500 "
                 "returns as of October, trouble in one theme became trouble for the whole index.",
                 "We read this as a market that is fine with bad news it can model (oil, rates) and jumpy about bad news it cannot "
                 "(whether AI spending earns a return). That second kind of uncertainty is not going away in 2027.",
             ]),
             ("box", "Positioning implication", [
                 "Selling volatility worked for most of the year and then gave back months of carry in two weeks. Optionality is cheap again after the December bounce (VIX 23 on 11 Dec, but well off the high).",
             ]),
         ]),

    # ------------------------------------------------------------------ 11
    dict(tag="Equities", toc="S&P 500: the year it turned",
         title="A good year that became a coin flip in six weeks",
         dek="The S&P 500 hit a record 7,819 on 6 October. Seven weeks later it closed at 6,910, an 11.6% drop, and nearly all of 2026's gain was gone.",
         blocks=[
             ("img", "g_spx_2026"),
             ("cols", [
                 "The year had three acts. A strong start (first-quarter earnings grew close to 28% year on year), a sharp war shock in "
                 "March and April, then a long grind higher into October on the back of AI capex and earnings that kept beating. In "
                 "early October the index was up more than 14% for the year.",
                 "Then the AI trade turned on itself. Rising yields, a CEO exit at the world's most valuable chipmaker and a record IPO "
                 "that soaked up $81bn of fresh supply arrived in the same month. The index fell 8.6% in the week to 20 November alone. "
                 "It has bounced since and sits about 9.6% below the record at 7,066 on 11 December, up 3.2% year to date.",
                 "How unusual is a 10% drawdown? Using Shiller's monthly data back to 1871, we found 48 occasions when the monthly "
                 "average first fell more than 10% below its prior high. The median return over the following 12 months was just +0.9%, and "
                 "only 52% of those episodes were positive a year later. Corrections are normal; the follow-through is a coin flip.",
             ]),
             ("box", "What this tells us", [
                 "Corrections are not automatically buying opportunities. The ones that ended well (2018, 2020, 2025) had the Fed cutting. This one has the Fed hiking.",
             ]),
         ]),

    # ------------------------------------------------------------------ 12
    dict(tag="Equities · Valuation", toc="CAPE: second-most expensive ever",
         title="The second-most expensive market in 145 years",
         dek="Shiller's CAPE ratio stands at 38.3. It has only been higher in the run-up to the dot-com peak.",
         blocks=[
             ("img", "g_cape_history"),
             ("cols", [
                 "The cyclically adjusted P/E divides the index by ten years of inflation-adjusted earnings, which smooths out booms and "
                 "busts. Its long-run median is 16.6. Today's reading of 38.3 sits in the 98th percentile of all months since 1881. It "
                 "peaked at 41.1 in August 2026, close to the 44.2 reached in late 1999.",
                 "Bulls have a fair counterargument. Today's index leaders have far higher margins and returns on capital than the "
                 "average company of the 1950s or 1970s, so a higher multiple is partly deserved. Accounting has changed too: "
                 "buybacks, stock compensation and intangible investment all push CAPE up relative to history.",
                 "We accept some of that. But even if you think the \"fair\" CAPE is 25 rather than 16, the market is still more than 50% "
                 "above it. Valuation is not a timing tool. It is a reasonable guide to the return you should expect over a decade, "
                 "which is what the next page tries to measure.",
             ]),
         ]),

    # ------------------------------------------------------------------ 13
    dict(tag="Equities · Long-term returns", toc="What CAPE says about the next decade",
         title="At this starting point, history says: don't expect much",
         dek="We regressed 10-year forward real returns on starting CAPE for 1,632 monthly observations. Today's valuation points to under 1% a year after inflation.",
         blocks=[
             ("img", "g_cape_fwd"),
             ("cols", [
                 "Method: we built a real total return index from Shiller's data (real prices plus reinvested real dividends), computed "
                 "the annualised return over the next 120 months from every month-end since 1881, and fitted it against the log of "
                 "starting CAPE. The relationship is clearly negative with an R² of 0.25. That is respectable for a single variable "
                 "trying to predict a decade of markets, but it also means three-quarters of the variance comes from other things.",
                 "At CAPE 38.3 the fitted line implies about <b>0.8% a year in real terms</b>, with a one-standard-error band of roughly "
                 "-3.6% to +5.3%. Every one of the 57 months that started with CAPE above 30 delivered between -5.9% and +4.5% real over "
                 "the next decade, with an average of -1.0%.",
                 "Add 2.5% inflation and the central estimate for US large caps is about 3.3% nominal a year. Compare that with a "
                 "10-year Treasury yielding close to 5%. For the first time since before the financial crisis, the bond is the asset "
                 "with the higher expected return in our framework.",
             ]),
             ("box", "Caveats, honestly", [
                 "Overlapping windows inflate the apparent precision. Treat the band as a rough guide, not a confidence interval.",
                 "Only 2016 and earlier starting points have a full 10-year forward window, so the most recent high-CAPE era is under-represented.",
             ]),
         ]),

    # ------------------------------------------------------------------ 14
    dict(tag="Equities · Risk premium", toc="Excess CAPE yield",
         title="Stocks pay you less than 1 point over real bonds",
         dek="The excess CAPE yield compares the earnings yield with the real yield on bonds. At 0.9pp it sits in the bottom 16% of its history.",
         blocks=[
             ("img", "g_ecy"),
             ("cols", [
                 "Earnings yield is just the inverse of CAPE: 1 / 38.3 ≈ 2.6%. From that we subtract a real bond yield, using the "
                 "10-year yield minus trailing ten-year average inflation (Shiller's own convention). What is left is a rough equity risk "
                 "premium: how much extra real return the stock market offers for taking equity risk.",
                 "Today that premium is 0.9 percentage points. It was briefly negative in 2000, ran at 3 to 6 points through most of the "
                 "2010s when bond yields were pinned near zero, and has been sliding since 2021 as real yields rose. The 2026 hikes "
                 "pushed it lower still.",
                 "This is the cleanest way to see why the market reacted so badly to the September and December hikes. When the premium "
                 "is thin, small changes in real yields matter a lot. A 50bp rise in real yields wipes out more than half of what equities "
                 "offer over bonds at current prices.",
             ]),
             ("box", "So what", [
                 "We do not think this signals an imminent crash; the premium was thin for years in the 1990s. It does mean equity returns in 2027 depend almost entirely on <b>earnings growth</b>, not multiple expansion.",
                 "Diversification into bonds finally pays. A 60/40 portfolio has a better expected risk-adjusted return than at any point in the last 15 years.",
             ]),
         ]),

    # ------------------------------------------------------------------ 15
    dict(tag="AI · Capex", toc="AI capex: the build-out",
         title="The biggest private build-out since the railways",
         dek="The four US hyperscalers plan to spend about $725bn on capex in 2026, up 77% from 2025. Moody's sees the wider group near $1tn in 2027.",
         blocks=[
             ("img", "g_ai_capex"),
             ("cols", [
                 "Microsoft, Alphabet, Amazon and Meta spent around $410bn on capex in 2025. After the first-quarter earnings calls of "
                 "2026, their combined plans reached roughly $725bn. Microsoft alone guided to $190bn for the calendar year, including "
                 "about $25bn that its CFO attributed to higher memory chip prices. Alphabet moved its range up twice; Meta lifted its "
                 "budget to $125-145bn. Moody's, which also counts Oracle and CoreWeave, now sees $785bn this year and close to $1tn in "
                 "2027.",
                 "There is real demand behind the money. Google Cloud's backlog passed $460bn in the first quarter. Microsoft's AI revenue "
                 "run-rate grew 123% year on year to $37bn. Hyperscalers added around $700bn of remaining performance obligations in two "
                 "quarters. This is not 1999, where much of the spending was by companies with no revenue.",
                 "The worry is the gap between spending and free cash flow. Outside Meta, the big spenders all reported falling free "
                 "cash flow early in the year, and the market started punishing capex raises that came without a clear monetisation story. "
                 "In July Microsoft and Amazon rallied on their numbers while Meta fell almost 10%.",
             ]),
         ]),

    # ------------------------------------------------------------------ 16
    dict(tag="AI · Markets", toc="Anthropic, Nvidia and concentration risk",
         title="The AI trade gets asked for receipts",
         dek="November gave us the largest IPO ever and the exit of the industry's most famous CEO in the same week.",
         blocks=[
             ("kpis", [("$81.3bn", "Anthropic IPO proceeds, the largest ever (18 Nov)", ""),
                       ("~$1.5tn", "Fully diluted value at the $83 IPO price", "o"),
                       ("$17.0bn", "Anthropic Q3 2026 revenue, from $376m a quarter 18 months earlier", "g"),
                       ("65-67%", "Share of S&P 500 returns from AI-linked stocks (Oct)", "r")]),
             ("cols", [
                 "Anthropic priced 980 million shares at $83 on 18 November, above its $70-78 range, raising $81.3bn and beating SpaceX's "
                 "June record of $75bn. With a $26bn private placement on top, total proceeds were about $107bn. The stock closed its "
                 "first day 17% higher, then fell 9% the next day as the broader AI sell-off hit. Revenue growth is extraordinary, but "
                 "so is the compute bill: the company spent nearly $9bn on infrastructure in the first half of 2026 alone.",
                 "A week earlier, on 12 November, Nvidia announced that Jensen Huang had resigned as CEO after 33 years, following an "
                 "independent board investigation. CFO Colette Kress became interim CEO. For a stock that is the single largest weight "
                 "in the S&P 500, key-person risk turned into index risk overnight.",
                 "Put together, November was the month investors stopped treating AI as one trade. Companies with clear revenue (cloud "
                 "providers with backlogs) held up better than those whose story depends on capex continuing to grow forever (parts of "
                 "the chip and power supply chain).",
             ]),
             ("box", "Our 2027 AI framework", [
                 "<b>Watch the ratio</b>, not the headline: hyperscaler capex divided by cloud plus AI revenue. If that ratio stops rising in 2027, the build-out is earning its keep.",
                 "<b>Concentration</b> is the portfolio risk. When two-thirds of index returns come from one theme, an equal-weight or value tilt is cheap insurance.",
                 "<b>Supply</b>: SpaceX and Anthropic alone added more than $150bn of new equity in 2026. More AI listings in 2027 would add to that.",
             ]),
         ]),

    # ------------------------------------------------------------------ 17
    dict(tag="Gold", toc="Gold: anatomy of a crash",
         title="Gold's crash: from $5,478 to $3,539 in ten months",
         dek="Gold had its best year since 1979 in 2025, set a record close on 29 January 2026, then fell 35% at the worst point.",
         blocks=[
             ("img", "g_gold_peaks"),
             ("cols", [
                 "The run-up was spectacular. Gold rose about two-thirds in 2025 and kept going in January, when heavy call option "
                 "buying forced dealers to buy more futures as prices rose, a feedback loop Goldman described as mechanical. The record "
                 "close of $5,477.79 came on 29 January. Silver hit $121 the same week. The next day silver fell 26% intraday, its "
                 "biggest drop on record.",
                 "The war briefly helped, but the bigger force was rates. Once the Fed started talking about hikes, the cost of holding a "
                 "metal that pays nothing went up and the dollar strengthened. The World Gold Council's own monitoring pointed to "
                 "leveraged futures traders as the main sellers while ETF holders mostly sat tight. Gold closed at a 14-month low of "
                 "$3,538.61 on 20 November and was $3,833 on 9 December, down 12% for the year.",
                 "We compared the 2026 fall with the 1980 and 2011 peaks using monthly averages. Nine months after each peak, gold was "
                 "down 2% (1980) and 10% (2011). In 2026 it is down 24%. That makes this the deepest early unwind of the three, although "
                 "1980 went on to lose far more over the following two years.",
             ]),
         ]),

    # ------------------------------------------------------------------ 18
    dict(tag="Gold · Real terms", toc="Real gold and real yields",
         title="Gold is cheaper, not cheap",
         dek="Even after the crash, gold in today's dollars is about 30% above the 1980 peak. And its link to real yields has changed sign.",
         blocks=[
             ("imgs", "g_gold_real", "g_gold_beta"),
             ("cols", [
                 "Deflated by US CPI, the 1980 peak is worth about $2,900 in today's money. Gold first beat that level in February 2025 "
                 "and topped out above $5,100 in real terms in early 2026. At $3,821 in November, the real price is still around 1.3 "
                 "times the 1980 high. Calling it cheap requires you to believe the world's demand for gold has permanently shifted.",
                 "The right-hand chart shows why some people do believe that. From 2008 to 2021, gold's five-year rolling sensitivity to "
                 "real yields averaged -4.6: a 1pp rise in real yields came with roughly a 4.6% fall in gold. From 2022 the relationship "
                 "broke as central banks bought heavily regardless of yields. Today the beta is +1.6, meaning gold and real yields have "
                 "moved in the same direction over the last five years.",
                 "Our read: the central bank bid is real and has lifted gold's floor. But the January blow-off was a positioning event "
                 "on top of that floor, and positioning has now mostly cleared. We would not chase it either way.",
             ]),
             ("box", "Gold view for 2027", [
                 "Range of $3,600-4,200 in our base case, with central banks providing support below $3,600.",
                 "Upside needs either a second Hormuz shock or the Fed reversing to cuts; downside needs real yields above 2%.",
             ]),
         ]),

    # ------------------------------------------------------------------ 19
    dict(tag="Gold · Central banks", toc="Central banks kept buying",
         title="Central banks bought the dip, at the fastest pace in two years",
         dek="Official sector purchases hit 321 tonnes in Q3 2026, up 42% on a year earlier, while speculators were selling.",
         blocks=[
             ("img", "g_cb_gold"),
             ("cols", [
                 "The World Gold Council's Q3 report shows central banks and other official institutions added a net 321 tonnes in the "
                 "third quarter, well above the five-year quarterly average of 227 tonnes and the highest since Q4 2024. Year-to-date "
                 "purchases reached 675 tonnes, 6% ahead of 2025, and the WGC expects the full year to at least match 2025's 848 tonnes.",
                 "Two details matter. First, only 120 tonnes of the Q3 total were reported by named central banks; the rest is the WGC's "
                 "estimate of unreported buying. That is why you will see different numbers quoted. Second, buying was concentrated: "
                 "Poland and China led reported purchases, and the People's Bank of China added 23 tonnes in September and 26 tonnes "
                 "in October.",
                 "Buying started the year slowly while prices were at records and accelerated as prices fell. That is the behaviour of a "
                 "long-term reserve manager, not a momentum trader, and it is the main reason we think the 2026 low is more likely a "
                 "floor than a waypoint.",
             ]),
             ("box", "Turkey angle", [
                 "TCMB's gold holdings are a big part of its reserve story. Gold made up about 61% of gross reserves in early December, so the price fall alone cut reported reserves sharply. More in Part 2.",
             ]),
         ]),

    # ------------------------------------------------------------------ 20
    dict(tag="De-dollarisation", toc="De-dollarisation: signal vs noise",
         title="De-dollarisation is a slow drift, not a run",
         dek="The dollar's share of world FX reserves was 56.7% in Q2 2026. It was about 72% in 2001. The direction is clear; the speed is not dramatic.",
         blocks=[
             ("img", "g_cofer"),
             ("cols", [
                 "IMF COFER data is the best public measure of what central banks actually hold. The dollar's share edged down to 56.70% "
                 "in Q2 2026 from 57.13% in Q1. Most of that move came from active euro buying: euro claims rose by nearly $100bn in the "
                 "quarter and the euro's share climbed to 20.60%. The renminbi rose to 2.11%. Total reserves were $13.22tn.",
                 "Quarter-to-quarter changes are noisy because COFER reports everything in dollars. When the dollar falls, non-dollar "
                 "holdings are worth more and the dollar share drops even if nobody trades. The IMF estimated that currency moves "
                 "explained 92% of the dollar share decline in Q2 2025. In Q1 2026 the opposite happened: the dollar rallied and its "
                 "share rose.",
                 "The bigger structural shift is gold. By 2025 gold had passed US Treasuries as a share of official reserves, although "
                 "the IMF notes that was mostly a price effect. Sanctions on Russia's reserves in 2022 changed the calculus for many "
                 "central banks: assets you cannot be cut off from became worth paying up for.",
             ]),
             ("box", "How we think about it", [
                 "The <b>reserve</b> role is eroding slowly toward euro, gold and \"other\" currencies. The <b>funding and invoicing</b> role is not: global trade, debt and FX turnover remain overwhelmingly dollar-based.",
                 "2026 is a good test. In the year of the de-dollarisation headline, the dollar rose 6% because rates and risk aversion still dominate.",
             ]),
         ]),

    # ------------------------------------------------------------------ 21
    dict(tag="De-dollarisation · Evidence", toc="Scorecard: what's really changing",
         title="A scorecard for the de-dollarisation debate",
         dek="We sorted the main claims into what the 2026 data supports, what it does not, and what is still open.",
         blocks=[
             ("table", lambda: T([
                 ["Central banks diversify reserves", "Supported", "USD share 56.7% vs ~72% in 2001; euro share up in Q2 2026; record gold buying 2022-2026"],
                 ["Gold replaces Treasuries", "Partly", "Gold passed Treasuries as a share of reserves in 2025, mostly from price gains, per the IMF"],
                 ["Renminbi becomes a reserve rival", "Not supported", "Share is 2.11%, up from 1.93% a year earlier; still tiny and capital controls remain"],
                 ["Dollar loses safe-haven status", "Not supported", "The dollar rallied ~9% from its January low through a war and a hiking cycle"],
                 ["US fiscal risk lifts term premium", "Supported", "10y yield reached its highest level since 2002 while the curve stayed flat"],
                 ["Fed independence premium", "Open", "Dollar weakness in late 2025 was partly blamed on Fed independence worries; the 2026 hikes eased that"],
                 ["Energy trade moves off the dollar", "Open", "War reshaped Gulf flows and Russia sanctions were eased; invoicing data lags"],
             ], ["Claim", "2026 verdict", "Evidence"])),
             ("cols", [
                 "The honest conclusion is less exciting than most headlines. There is a genuine, slow move away from dollar reserves, "
                 "mostly into euros and gold, driven by sanctions risk more than economics. There is no sign yet of the dollar losing its "
                 "role in trade, funding or as the asset people run to when things break.",
                 "For investors the practical takeaway is that gold now has a structural buyer that did not exist before 2022, and that "
                 "the dollar can still rally hard in shocks. A portfolio that assumes a one-way dollar decline got punished in 2026.",
             ]),
             ("box", "What would make us call it a regime change", [
                 "The dollar share of reserves falling below 55% <b>while the dollar is rising</b>. That would rule out valuation effects and show genuine selling.",
                 "A major Gulf producer pricing a meaningful share of oil exports in a currency other than the dollar on a lasting basis.",
                 "Foreign official holdings of US Treasuries falling in a year when the US economy is outperforming.",
                 "None of these happened in 2026. Until one does, we treat de-dollarisation as a slow trend to own through gold, not a crash to trade.",
             ]),
         ]),

    # ------------------------------------------------------------------ 22
    dict(tag="Other assets", toc="Crypto, commodities, international equities",
         title="The rest of the map: crypto, commodities, the world ex-US",
         dek="Bitcoin had its worst year since 2022. International equities beat the US for a second year. Gas barely moved.",
         blocks=[
             ("kpis", [("-32%", "Bitcoin YTD (1 Dec), about $61k; -23% in November alone", "r"),
                       ("+18.4%", "Nikkei 225 YTD (7 Dec), best of the majors we track", "g"),
                       ("$3.39", "Henry Hub average 2026, vs $3.52 in 2025", ""),
                       ("+6.1%", "Our dollar index YTD", "o")]),
             ("h2", "Crypto"),
             ("p", "Bitcoin's 2026 is a clean case study of an asset that depends on liquidity. It started the year below $90k after "
                   "a soft 2025, never got going, and fell 23% in November as the Fed hiked and the AI trade cracked. A major exchange "
                   "breach and quantum-security worries did not help. At about $61k it is down 32% for the year. Standard Chartered had "
                   "a $150k target for 2026 as late as December 2025. We would not read this as the end of crypto, but it settles the "
                   "\"digital gold\" debate for now: in 2026 it behaved like a leveraged Nasdaq."),
             ("h2", "International equities"),
             ("p", "Non-US markets beat the S&P 500 again. Japan led as higher rates helped banks and a weak yen helped exporters. "
                   "Emerging markets were split: AI hardware exporters like South Korea and Taiwan had strong runs early in the year "
                   "and suffered in November, while energy importers took the oil hit. Higher energy prices hurt Europe and Asia more "
                   "than the US, which is now a net energy exporter."),
             ("h2", "Natural gas and the rest"),
             ("p", "The US gas price was the dog that did not bark: Henry Hub averaged about $3.39 in 2026, slightly below 2025, because "
                   "US supply is domestic. The pain was in Europe and Asia, where damage to Qatari LNG infrastructure pushed a "
                   "promised wave of new supply back by about two years, according to the IEA. Copper broke above $14,000 a tonne in "
                   "January before getting caught in the metals sell-off."),
             ("h2", "Europe and defence"),
             ("p", "Europe had the worst of both worlds on energy, with euro-area energy inflation above 14% by September and an ECB "
                   "forced to hike into weak growth. The offset is defence. With the Russia-Ukraine war in its fifth year and doubts "
                   "about the US security umbrella, European rearmament now looks structural rather than cyclical, a view shared by "
                   "several large asset managers in their mid-year updates. Turkey's ASELSAN, the best performer in BIST 30 early in "
                   "the year, rode the same theme."),
         ]),

    # ------------------------------------------------------------------ 23
    dict(tag="Outlook · Scenarios", toc="2027 scenarios",
         title="2027: three scenarios and what each one does to markets",
         dek="Our base case is sticky inflation that fades through the year. The bear case is worth more attention than the market is giving it.",
         blocks=[
             ("table", lambda: T([
                 ["Base: sticky, then slower", "50%", "4.50-4.75%", "4.6-5.0%", "$75-90", "$3,600-4,200", "7,200-7,800"],
                 ["Bull: Hormuz reopens, AI earns its keep", "20%", "4.00-4.25%", "4.0-4.4%", "$60-70", "$3,300-3,800", "8,000-8,600"],
                 ["Bear: stagflation + capex cut", "30%", "4.75-5.25%", "5.2-5.8%", "$110+", "$4,300-5,000", "5,800-6,500"],
             ], ["Scenario", "Prob.", "Fed funds end-27", "US 10y", "Brent", "Gold", "S&P 500"],
                 num=("Prob.", "Fed funds end-27", "US 10y", "Brent", "Gold", "S&P 500"))),
             ("h2", "Base case (50%): sticky, then slower"),
             ("p", "The war settles into a low-intensity standoff, Gulf exports keep slowly normalising and Brent drifts in the $75-90 "
                   "range. Oil base effects pull US headline CPI below 3% by the summer, which lets the Fed stop after one more hike "
                   "rather than the two in the dots. Earnings grow high single digits but valuations compress a little. Equities end "
                   "roughly flat to modestly up; bonds outperform cash for the first time in years."),
             ("h2", "Bull case (20%): Hormuz reopens and AI earns its keep"),
             ("p", "A durable deal reopens the strait. Oil falls to the $60s, the Fed is done, and the 2026 capex wave starts showing "
                   "up in cloud and AI revenue fast enough to justify it. This is the scenario where the S&P makes new highs and the "
                   "dollar weakens, which is good news for emerging markets, including Turkey."),
             ("h2", "Bear case (30%): stagflation plus a capex cut"),
             ("p", "A second Hormuz shock pushes Brent above $110 while one or more hyperscalers cuts its capex plan. Inflation "
                   "rises again, the Fed hikes three or four times, and earnings fall. This is the 1970s-style mix where stocks and "
                   "bonds fall together. Gold and the dollar are the hedges, as they were in March 2026."),
         ]),

    # ------------------------------------------------------------------ 24
    dict(tag="Outlook · Long-term assumptions", toc="10-year return assumptions",
         title="Our 10-year assumptions: bonds are back",
         dek="In the spirit of the big banks' long-term capital market assumptions, here is our own version built only from the data in this report.",
         blocks=[
             ("table", lambda: T([
                 ["US large-cap equities", "3.3%", "CAPE regression at 38.3 gives 0.8% real, plus 2.5% inflation"],
                 ["US 10-year Treasury", "5.0%", "Starting yield, which historically explains most of a bond's 10-year return"],
                 ["US cash", "3.8%", "Average of the Fed's projected path for 2027-2029 and the 3.4% longer-run rate"],
                 ["US 60/40", "4.0%", "Weighted average, no rebalancing bonus assumed"],
                 ["Gold", "3.0%", "0.5% real, below its post-1971 average, because the real price is still ~1.3x the 1980 top"],
             ], ["Asset (USD)", "Exp. return p.a.", "How we got there"], num=("Exp. return p.a.",))),
             ("cols", [
                 "These numbers are deliberately simple. Every input is in the repository and you can change them. The equity figure "
                 "comes straight from the CAPE regression earlier in this section. The bond figure is just the yield. Cash is the average of where the "
                 "Fed says rates are going. Gold is a judgement call, because gold has no cash flows to discount.",
                 "The headline is that for the first time in roughly fifteen years, a plain 10-year Treasury offers a higher expected "
                 "return than US equities in our framework. That does not mean you should sell stocks; the range of outcomes for "
                 "equities is wide and the upside tail is real. It means the reward for taking equity risk is unusually small, and "
                 "the reward for owning duration is unusually large.",
                 "These are our assumptions, not forecasts of next year, and certainly not advice. Big houses like J.P. Morgan publish "
                 "far more detailed versions with dozens of asset classes; ours is a transparent, reproducible starting point.",
             ]),
             ("box", "How to reproduce", [
                 "<code>python -m src.fetch</code> then <code>python -m src.run_all</code>. The table lands in <code>output/tables/ten_year_assumptions.csv</code>.",
             ]),
         ]),

    # ------------------------------------------------------------------ 25
    dict(tag="Outlook · Checklist", toc="What we're watching in 2027",
         title="The 2027 dashboard: ten things that will tell us we're wrong",
         dek="Scenarios are only useful if you know what would make you switch between them. These are our triggers.",
         blocks=[
             ("table", lambda: T([
                 ["1", "Hormuz daily tanker transits", "Back above 100 a day", "Stuck below 50 or new attacks"],
                 ["2", "Brent front-month", "Below $75", "Above $110"],
                 ["3", "US core PCE (3m annualised)", "Below 2.5%", "Above 3.5%"],
                 ["4", "Fed dots / Warsh guidance", "Hikes taken out", "A third 2027 hike priced"],
                 ["5", "US 10y real yield", "Below 1%", "Above 2%"],
                 ["6", "Hyperscaler capex guidance", "Growing with cloud revenue", "Any big name cutting"],
                 ["7", "S&P 500 equal-weight vs cap-weight", "Equal-weight leading", "Mega-cap only rally"],
                 ["8", "Central bank gold buying (WGC)", "Above 200t a quarter", "Below 150t"],
                 ["9", "USD/JPY", "Below 150", "Above 165 (carry stress)"],
                 ["10", "COFER dollar share", "Stable around 57%", "Below 55%"],
             ], ["#", "Indicator", "Bull signal", "Bear signal"])),
             ("p", "We will update this dashboard each quarter in the Markets Lab repository. If you only have time to watch three, make "
                   "them the Hormuz transit count, core PCE and hyperscaler capex guidance. Between them they explain most of what "
                   "happened in 2026."),
         ]),
]
