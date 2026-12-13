"""Extra pages spliced into the global and Turkey sections by build.py."""
from build_helpers import T

GLOBAL_AFTER = {
    # inserted after the page whose toc matches the key
    "S&P 500: the year it turned": dict(
        tag="Equities · Earnings", toc="Earnings vs the multiple",
        title="Earnings grew 25%. The market paid less for them.",
        dek="Trailing S&P 500 earnings rose about 25% between December 2025 and September 2026. Prices rose 12%. The trailing P/E fell from 29 to 26.",
        blocks=[
            ("img", "g_earnings_price"),
            ("cols", [
                "This is the chart that gets lost in the AI sell-off headlines. Using Shiller's monthly series, trailing 12-month "
                "reported earnings went from about 236 at the end of 2025 to 296 by September 2026, a 25% jump. The monthly average "
                "price of the index rose 12% over the same window. The difference shows up as multiple compression: the trailing P/E "
                "fell from about 29.1 in January to 26.0 in September.",
                "In other words, 2026 was not a year where investors fell out of love with US companies. Profits were excellent, "
                "helped by AI spending flowing through to chipmakers, cloud providers and the industrial supply chain. What changed "
                "was the price of money. With real yields up and the Fed hiking, the market demanded a bigger discount on those "
                "profits.",
                "That is actually a healthier setup for 2027 than the one at the start of 2026. A market that de-rates while earnings "
                "grow is digesting its gains rather than building a bubble. The catch is that earnings growth this strong rarely "
                "repeats, and much of it came from the same AI capex that now has to prove itself.",
            ]),
            ("box", "Key number", [
                "Trailing P/E down about 3 points in nine months while EPS grew 25%. If 2027 earnings grow 10% and the multiple holds, the index rises about 10%. If the multiple falls another 3 points, it goes nowhere.",
            ]),
        ]),
    "Excess CAPE yield": dict(
        tag="Equities · Inflation regimes", toc="Returns by inflation regime",
        title="Above 4% inflation, the equity math gets much worse",
        dek="We sorted every month since 1900 by the inflation rate at the time and looked at the S&P 500's real return over the next year.",
        blocks=[
            ("img", "g_infl_regimes"),
            ("table", lambda: T([
                ["Below 0%", "16.4%", "258", "72%"], ["0-2%", "12.8%", "334", "77%"], ["2-3%", "10.3%", "263", "79%"],
                ["3-4%", "9.1%", "193", "72%"], ["4-6%", "4.5%", "170", "52%"], ["Above 6%", "3.2%", "294", "55%"],
            ], ["Starting US CPI", "Median real 12m return", "Months", "% positive"],
                num=("Median real 12m return", "Months", "% positive"))),
            ("cols", [
                "The pattern is steady: the higher inflation is when you buy, the lower your real return over the next year, and the "
                "less reliable it becomes. Below 3% inflation, stocks delivered a positive real return in the next 12 months more than "
                "three-quarters of the time. Above 4%, it is close to a coin flip.",
                "US CPI is 3.7% today, right at the boundary. Direction matters as much as level. Within the 3-4.5% band, when "
                "inflation had been rising over the previous six months the median next-year real return was 5.2%. When it had been "
                "falling, it was 13.6%. That is the single best argument for our base case: if oil base effects push inflation down "
                "through 2027, history says the equity backdrop improves noticeably.",
            ]),
        ]),
    "Returns by inflation regime": dict(
        tag="Multi-asset · Correlation", toc="Stocks and bonds: the hedge that broke",
        title="When inflation runs hot, bonds stop hedging stocks",
        dek="For twenty years a balanced portfolio worked because bonds rose when stocks fell. That relationship depends on inflation staying low.",
        blocks=[
            ("img", "g_stock_bond_corr"),
            ("cols", [
                "We computed a rolling 36-month correlation between monthly S&P 500 total returns and an approximate 10-year Treasury "
                "return (yield income plus price change, assuming eight years of duration), going back to 1950. Shaded periods are "
                "when US CPI was above 3%.",
                "The picture is clear. In the inflationary 1970s and 1980s the correlation averaged about +0.3: stocks and bonds fell "
                "together. From 2000 to 2020, with inflation low and stable, it averaged -0.28, which is why 60/40 portfolios had such a "
                "good run. After the 2022 inflation shock it flipped positive again, peaking near +0.57 in 2024, and stayed slightly "
                "positive through most of 2026.",
                "It only turned negative again in the last few weeks (-0.18), because the November AI sell-off was a growth scare and "
                "bonds rallied while stocks fell. That is the first sign in four years of bonds doing their old job. Whether it lasts "
                "depends on inflation: if CPI heads back toward 2.5%, the hedge comes back. If the oil shock returns, it breaks again.",
            ]),
            ("box", "Portfolio implication", [
                "With 10-year yields near 5%, bonds now pay you to own them even if the hedge is imperfect. That is the big change from 2021, when you were paid nothing for owning a hedge that did not work.",
                "Real assets and trend-following strategies were the diversifiers that worked when the stock-bond correlation was positive. Gold did that job in March 2026 but not in November.",
            ]),
        ]),
    "Central banks kept buying": dict(
        tag="Commodities · Relative value", toc="Gold/oil and Brent/WTI",
        title="Two ratios that tell the 2026 story",
        dek="Gold priced in barrels of oil halved from its record. And the gap between Brent and WTI showed exactly where the war hurt.",
        blocks=[
            ("img", "g_gold_oil"),
            ("img", "g_brent_wti"),
            ("cols", [
                "The gold/oil ratio hit almost 69 barrels per ounce in 2025, a record, when gold was soaring and oil was cheap. In 2026 "
                "both legs reversed, and by October the ratio had dropped to 33. It is about 40 now, still more than double its median "
                "of 18 since 1990. Either gold is still expensive or oil is still cheap relative to history, and our scenarios lean "
                "toward the first.",
                "The Brent-WTI spread averaged $3.6 a barrel in 2025. In 2026 it averaged $9.8 and peaked above $37 on the spot "
                "market. The US produces its own oil and exports it, so WTI was insulated. Brent prices the barrels that were "
                "actually missing. For US consumers that meant a smaller shock than Europe or Asia, which is a big part of why the US "
                "dollar and US growth held up better.",
            ]),
        ]),
}

GLOBAL_EXTRA_BLOCKS = {
    "Anthropic, Nvidia and concentration risk": ("table", lambda: T([
        ["Microsoft", "~$190bn (calendar 2026)", "Includes ~$25bn from higher memory prices"],
        ["Alphabet", "$195-205bn", "Raised twice during the year"],
        ["Amazon", "~$200bn", "Guided in February"],
        ["Meta", "$130-145bn", "Includes finance lease principal"],
        ["Oracle", "~$70bn (FY2027)", "Fiscal year ends May"],
    ], ["Company", "2026 capex plan", "Note"])),
    "De-dollarisation: signal vs noise": ("kpis", [("56.7%", "USD share of allocated FX reserves, Q2 2026", ""),
                                                  ("20.6%", "Euro share, up from 20.0% in Q1", "o"),
                                                  ("2.11%", "Renminbi share", "r"),
                                                  ("$13.2tn", "Total FX reserves, Q2 2026", "g")]),
    "2027 scenarios": ("table", lambda: T([
        ["US equities", "Flat to +5%", "+10-20%", "-15-25%"],
        ["US 10y Treasuries", "Positive, beats cash", "Strong gains", "Losses"],
        ["US dollar", "Peaks H1, then softer", "Weaker", "Stronger"],
        ["Gold", "Range-bound", "Soft", "Strong"],
        ["Oil", "$75-90", "$60-70", "$110+"],
        ["EM incl. Turkey", "Selective gains", "Best scenario", "Worst scenario"],
    ], ["Asset", "Base (50%)", "Bull (20%)", "Bear (30%)"])),
    "What we're watching in 2027": ("box", "If we had to build a portfolio around this view (not advice)", [
        "Extend bond duration gradually: 10-year yields near 5% offer the best starting point in 15 years.",
        "Within equities, tilt toward equal-weight and quality over mega-cap AI; keep some energy exposure as a war hedge.",
        "Hold gold as insurance, not as a momentum trade; central bank demand gives it a floor.",
        "Keep dry powder for EM, including Turkey, if Hormuz reopens and the dollar peaks.",
    ]),
}

GLOBAL_EXTRA_IMG = {"10-year return assumptions": "g_ltcma"}

TURKEY_AFTER = {
    "Real and dollar returns": dict(
        tag="Türkiye · Savers", toc="A Turkish saver's 2026",
        title="What actually protected a Turkish saver in 2026?",
        dek="We compared the five things most Turkish households actually hold. Only one beat inflation.",
        blocks=[
            ("img", "t_saver_menu"),
            ("table", lambda: T([
                ["TL cash at policy rate", "+41.7%", "+9.9%"], ["US dollar", "+19.2%", "-7.5%"], ["Euro", "+10.0%", "-14.7%"],
                ["Gram gold", "+1.1%", "-21.6%"], ["BIST 100", "-4.3%", "-25.8%"],
            ], ["Asset (in TL)", "Nominal", "Real (vs 28.9% CPI)"], num=("Nominal", "Real (vs 28.9% CPI)"))),
            ("cols", [
                "This is the year Turkish savers' instincts were wrong. The traditional hedges, dollars, euros and gold, all lost "
                "money after inflation. Gold was the worst of the three: gram gold in TL barely moved, because the 12% fall in the "
                "dollar gold price almost exactly offset the 19% rise in USD/TRY. Real loss: about 22%.",
                "The winner was the boring option. Lira cash compounding at the policy rate (we use the policy rate, compounded and "
                "before withholding tax, as a proxy for deposit and money market returns) earned about 42% nominal and 10% real. "
                "That is the programme working as designed: high real rates plus a slow lira make local currency savings the best "
                "choice. It is also why the September money market fund crisis hurt so much; it hit the one product that was "
                "actually working for households.",
            ]),
        ]),
}

TURKEY_EXTRA_BLOCKS = {
    "Turkey at a glance": ("table", lambda: T([
        ["End-2026 inflation", "23.3% (economists, Dec 2025)", "~30%"],
        ["USD/TRY end-2026", "50-52.5 (Tacirler, Garanti BBVA, Gedik)", "51.2 (11 Dec)"],
        ["BIST 100 target", "14,500 to 16,000+", "10,776"],
        ["TCMB interim target", "16%", "Raised to 24%"],
    ], ["What the street expected", "Start of 2026", "Reality"])),
    "What we're watching in Turkey": ("box", "How we would think about Turkish assets (not advice)", [
        "TL rates: a 37% 10-year yield is attractive if you believe CPI falls toward 23%. It is the cleanest way to express the base case.",
        "TL cash and short bills remain the low-risk default while real rates stay positive.",
        "BIST: wait for January's CPI print and the first TCMB cut; banks are the most rate-sensitive way in.",
        "Hedge: keep part of savings in hard currency as insurance against the bear case, accepting the cost in a good year.",
    ], "red"),
}
