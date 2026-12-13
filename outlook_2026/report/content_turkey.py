"""Türkiye section."""
from build_helpers import divider, T

PAGES = [
    divider("02", "Türkiye",
            "Turkey entered 2026 with falling inflation, a 7-year low in CDS, record reserves and the best January for the stock "
            "market since 2001. It ends the year with inflation stuck at 30%, reserves down $78bn from the peak, a fund crisis and "
            "BIST 100 down a fifth in dollars. This part explains how, using the same data-first approach.",
            toc="Türkiye", turkey=True),

    # ------------------------------------------------------------------ 1
    dict(tag="Türkiye · Dashboard", toc="Turkey at a glance",
         title="Turkey in 2026: key numbers",
         dek="Eight figures that summarise the year. Each one gets its own page in this section.",
         blocks=[
             ("kpis", [("30.1%", "CPI y/y in November, vs 30.9% in Dec 2025. Target was 16%, now 24%", "r"),
                       ("36%", "TCMB policy rate, down only 200bp in 2026", ""),
                       ("51.21", "USD/TRY on 11 Dec, +19.2% YTD (lira -16.1%)", "o"),
                       ("+5.3%", "Real lira appreciation vs USD, Jan to Oct (our calc)", "g")]),
             ("kpis", [("-19.7%", "BIST 100 in USD terms YTD; -4.3% in TL, -25.8% in real TL", "r"),
                       ("$140bn", "TCMB gross reserves (4 Dec), from a $218bn peak in January", "o"),
                       ("280bp", "5y CDS on 4 Dec, up from a 204bp low in January", ""),
                       ("+18.3%", "USD return on TRY cash at the policy rate, 2026 to date", "g")]),
             ("cols", [
                 "Turkey's stabilisation programme went through three separate shocks this year and stayed in place. The Iran war arrived in "
                 "February and pushed up energy prices for a country that imports two-thirds of its energy. Global rates rose from "
                 "September, which pulled foreign money out of local bonds. And in mid-September a domestic fund crisis froze 131 "
                 "investment funds and triggered a run on money market funds.",
                 "Through all of it, the central bank kept the lira on a slow, predictable path and the economy kept growing. What it "
                 "did not manage was the main goal: inflation ended the year near where it started. The 2026 interim target moved from "
                 "16% to 24%, and the year-end forecast from 18% to 29.5%.",
                 "Our assessment: the programme got through a very difficult year, but at the cost of reserves and time. "
                 "2027 has to deliver the disinflation that 2026 did not.",
             ]),
             ("box", "Key dates", [
                 "22 Jan: cut to 37%. 28 Feb: war starts. 12 Mar: TCMB holds, keeps 40% overnight lending rate. 15-17 Sep: fund defaults and SPK closes funds. 22 Oct: cut to 36%. 12 Nov: forecast raised to 29.5%. 10 Dec: hold at 36%.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 2
    dict(tag="Türkiye · History", toc="The long view on inflation",
         title="Turkey's third high-inflation period in sixty years",
         dek="Before we look at 2026, a reminder of why disinflation in Turkey is hard: the country has lived through two long inflation eras already.",
         blocks=[
             ("img", "t_inflation_history"),
             ("cols", [
                 "World Bank data shows annual average inflation above 50% for most of 1979-1999, with the 1990s averaging 77%. "
                 "It took a banking crisis, an IMF programme, an independent central bank and a currency redenomination to bring it "
                 "into single digits by the mid-2000s. That low-inflation decade (roughly 2004-2016, averaging about 8%) is the "
                 "exception in Turkey's modern history.",
                 "The current era started in 2018 with a currency crisis, then accelerated after the unorthodox rate cuts of 2021. "
                 "Annual average inflation hit 72% in 2022, 54% in 2023, 59% in 2024 and 35% in 2025. The programme launched in mid-2023 "
                 "under Finance Minister Şimşek and Governor Karahan took annual CPI from a 75% peak in May 2024 to 31% by the end of "
                 "2025.",
                 "History suggests the last leg is the hardest. In the 2000s, getting from 45% to single digits took two to three years and "
                 "was helped by a strong global economy. Turkey had no such support in 2026.",
             ]),
             ("box", "Why this matters for 2026", [
                 "Decades of high inflation leave deep indexation habits in rents, wages and services pricing, which keep inflation sticky long after the original shock has passed. The 2026 data fits that pattern.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 3
    dict(tag="Türkiye · Inflation", toc="Disinflation hit a wall",
         title="Disinflation stalled at around 30%",
         dek="Annual CPI was 30.9% at the end of 2025 and 30.1% in November 2026. Eleven months, less than one point of progress.",
         blocks=[
             ("img", "t_cpi_yoy"),
             ("cols", [
                 "The chart puts three lines together. Headline CPI (navy) fell fast through 2025, flattened around 31% from late 2025 "
                 "and spent 2026 between 29.7% and 32.6%. The policy rate (blue) followed it down until January, then stopped. The "
                 "orange dashed line is the most useful: three-month annualised inflation, compounded from monthly prints. It shows "
                 "the momentum underneath the headline.",
                 "In the war months the momentum line shot above 45%, driven by energy and the April price hikes. "
                 "Since the summer it has come back down, and in November it was 24.5%. If that holds, headline inflation can fall "
                 "quickly in the first half of 2027 as the January and April 2026 spikes drop out of the annual figure.",
                 "Average monthly inflation in 2026 was 2.34%, actually higher than the 2.02% average from February to December 2025. "
                 "Services remain the problem. Mid-year, services inflation was close to 40% while core goods ran at about 17%. "
                 "Rents, education and health are where indexation is strongest.",
             ]),
         ]),

    # ------------------------------------------------------------------ 4
    dict(tag="Türkiye · Inflation", toc="Monthly prints and the January problem",
         title="Monthly inflation: the January reset and the April energy shock",
         dek="Two months did most of the damage. Without January and April, 2026 would have looked like steady progress.",
         blocks=[
             ("img", "t_cpi_mom"),
             ("cols", [
                 "January 2026 printed 4.84% month on month, almost identical to January 2025 (5.03%). That is the annual reset: "
                 "minimum wage, administered prices, tobacco and many service contracts all reprice at the start of the year. Food "
                 "rose 6.6% in that month alone. Until Turkey breaks the habit of backward-looking January price setting, every year "
                 "starts with a big hole.",
                 "April's 4.18% was the war. Energy prices fed through, and the second-round effects on transport and food kept "
                 "monthly prints between 1.7% and 2.6% through the autumn. November's 1.11% was the best non-summer reading of the "
                 "year and a good sign heading into 2027.",
                 "For the November 2026 print, the gap between TÜİK's 30.1% and the independent ENAG estimate (44.6%) is also worth "
                 "noting. We use the official series throughout because it is what policy, contracts and the bond market use, but "
                 "perceived inflation among households is clearly higher, which feeds back into wage demands.",
             ]),
             ("box", "What to watch in January 2027", [
                 "The size of the minimum wage increase relative to the 21% target for 2027. Anything well above it locks in another 4%+ January print.",
                 "Administered price hikes (energy, tobacco, bridges and highways). These are set by the government, so they show how far Ankara is willing to go on disinflation.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 5
    dict(tag="Türkiye · Central bank", toc="The forecast that kept moving",
         title="Four inflation reports, four upward revisions",
         dek="TCMB's year-end 2026 forecast went from 15-21% in February to 29.5% in November. The interim target went from 16% to 24%.",
         blocks=[
             ("img", "t_cbrt_fcst"),
             ("cols", [
                 "In February, Governor Karahan presented a 15-21% range for end-2026 inflation with a 16% interim target. By May the "
                 "war had changed the picture and the forecast rose to 26%, with the interim target lifted to 24%. August took it to 28% "
                 "and November to 29.5%. November's actual print of 30.1% suggests the final number will land right on that forecast.",
                 "Further out, the November report put 2027 at 21% (it was 9% in February) and 2028 at 13.5%, with a path to 9% in 2029 "
                 "and the 5% medium-term target after that. Compared with the February plan, the return to low inflation has slipped by about "
                 "two years.",
                 "Credibility matters here because the programme works through expectations. Former TCMB chief economist Hakan Kara "
                 "argued back in late 2025 that the original 16% target was unrealistic and should have been 22-26%. That turned out "
                 "to be close. When targets move this often, wage and price setters start ignoring them and look at past inflation "
                 "instead, which slows disinflation further.",
             ]),
             ("table", lambda: T([
                 ["2026-I (Feb)", "15-21% (mid 18%)", "16%", "9% / 8%"],
                 ["2026-II (May)", "26%", "24%", "15% / 9%"],
                 ["2026-III (Aug)", "28%", "24%", "15% / 9%"],
                 ["2026-IV (Nov)", "29.5%", "24%", "21% / 13.5%"],
             ], ["Report", "End-2026 forecast", "2026 interim target", "2027 / 2028 targets"])),
         ]),

    # ------------------------------------------------------------------ 6
    dict(tag="Türkiye · Monetary policy", toc="Real rates and the policy toolkit",
         title="The real policy rate stayed positive all year",
         dek="The ex-post real policy rate was 4.6% in November. Against three-month momentum it is closer to 9%.",
         blocks=[
             ("img", "t_real_rate"),
             ("cols", [
                 "We compute the real rate the proper way, (1 + policy rate) / (1 + inflation) - 1, using the monthly average policy "
                 "rate against annual CPI. It was 5.8% in December 2025, peaked near 8.8% in mid-2025 when the policy rate was still "
                 "46%, and has hovered between 3.3% and 5.6% this year. If you use three-month annualised inflation instead, today's "
                 "real rate is about 9.3%, which is genuinely tight.",
                 "The headline rate does not tell the whole story. In 2026 TCMB also used the interest rate corridor. With the overnight "
                 "lending rate at 40%, the bank could tighten actual funding conditions without touching the 1-week repo rate, and "
                 "weekly repo auctions were only resumed in late August. After the October cut, bank funding costs still sat near 39%, "
                 "well above the 36% policy rate. Add macroprudential credit growth caps and you get a policy stance that is tighter "
                 "than the 36% suggests.",
                 "This matters for reading 2027. Markets expect cuts to restart around March. The TCMB can deliver cuts in the policy "
                 "rate while keeping effective funding tight, which is what we expect it to do.",
             ]),
             ("box", "Our view", [
                 "Policy was tight enough to keep the lira stable and stop inflation from re-accelerating, but not tight enough to bring it down quickly during a war.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 7
    dict(tag="Türkiye · Lira", toc="The crawling peg",
         title="The lira lost 16% against the dollar but gained in real terms",
         dek="USD/TRY rose by 1.0-2.0% almost every month, slower than prices. That gap is the core of the programme.",
         blocks=[
             ("img", "t_lira_real"),
             ("cols", [
                 "The navy line is USD/TRY, indexed to December 2025. The orange line is Turkish CPI divided by US CPI, which is how "
                 "much the lira should have weakened just to stay flat in real terms. The shaded gap is real appreciation: by October "
                 "the lira had gained about 5.3% in real terms against the dollar. Endeks24's independent calculation for September "
                 "(4.8%) is consistent with ours, and the TCMB's own CPI-based real effective exchange rate rose from 98.9 to 105.5 "
                 "over the same period.",
                 "This is deliberate. A slowly appreciating real currency is one of the main tools for pulling down goods inflation, and "
                 "core goods inflation did fall to the mid-teens. The cost is export competitiveness, which is why exporters keep "
                 "complaining, and a steady drain on reserves whenever confidence wobbles.",
                 "USD/TRY ended 2025 at 42.95, closed June at 46.64, crossed 50 in November and was 51.21 on 11 December. The monthly "
                 "moves never exceeded 2%, even in March and September. For a year with a war and a fund crisis, that is a very "
                 "stable chart, which is what the central bank was aiming for.",
             ]),
         ]),

    # ------------------------------------------------------------------ 8
    dict(tag="Türkiye · Carry", toc="Carry trade P&L",
         title="Carry trade: an 18% return in dollars",
         dek="Holding lira cash at the policy rate returned about 18.3% in USD terms from January to 11 December, versus 3.5% for dollar cash.",
         blocks=[
             ("img", "t_carry"),
             ("cols", [
                 "Method: each month, earn the TCMB policy rate on lira for the actual number of days, then convert back at the "
                 "month-end USD/TRY rate. Compare with earning the Fed funds midpoint on dollars. No leverage, no costs, no taxes, "
                 "and we use the policy rate rather than deposit or money market rates, which were often higher. So this is a "
                 "conservative estimate of what the trade earned.",
                 "The result: +18.3% in dollars versus +3.5% for dollar cash, an excess return of about 14.8 percentage points. More "
                 "striking, not a single month was negative in dollar terms. The worst month (June) still made 1.05%. The managed "
                 "lira path meant the interest rate gap was never eaten by a sudden depreciation.",
                 "This is why foreign money kept coming back to Turkish assets even after each shock, and why the carry trade's health "
                 "is now one of the main things the TCMB manages. In November, part of the jump in bond yields came from foreign "
                 "investors selling local bonds.",
             ]),
             ("box", "Risks", [
                 "Carry trades make small, steady gains and occasionally large losses. Turkey's history includes several sudden devaluations (2018, 2021, March 2025). The steady line above is a product of policy, and policy can change.",
                 "In our bear case for 2027 the lira falls about 40%, which would wipe out more than two years of carry in one go.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 9
    dict(tag="Türkiye · Reserves", toc="Reserves: the shock absorber",
         title="Reserves fell $78bn from the January peak",
         dek="Gross reserves hit a record $218bn on 30 January. By 4 December they were $140bn, and net reserves excluding swaps were roughly zero.",
         blocks=[
             ("img", "t_reserves"),
             ("cols", [
                 "The fall had two causes. The first is gold. The TCMB holds a large share of its reserves in gold, so when the gold "
                 "price fell 35% from peak to trough, reported reserves dropped mechanically. Gold holdings were worth $116.9bn at the "
                 "end of 2025 and $85.8bn in early December.",
                 "The second is real selling. Foreign currency assets fell from about $77bn to $46.9bn as the central bank used FX to "
                 "keep the lira on its path through the year's stress episodes: the war in March, the fund crisis in September and "
                 "the global sell-off in November. Net reserves fell from $79.8bn to $33.3bn. Net reserves excluding swaps, the measure "
                 "markets watch most closely, went from $67.5bn to just $0.3bn after briefly turning negative in late November.",
                 "Reserves are the shock absorber in a managed currency regime, so using them in a shock year is the system working. "
                 "The issue is the size of the cushion left for 2027. The first week of December showed a $3.6bn rebound, which helps, "
                 "but the buffer is thinner than it has been since mid-2024.",
             ]),
             ("box", "What to watch", [
                 "Net reserves excluding swaps, published every Thursday. A sustained move back above $20bn would signal that the post-crisis outflow is over.",
                 "Gold price: every $100/oz move in gold changes TCMB's gold holdings by roughly $2.2bn at current volumes (our estimate from the December data).",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 10
    dict(tag="Türkiye · External balance", toc="Current account and the energy bill",
         title="The war added about $14bn to the energy bill, but the current account held up",
         dek="Rolling 12-month deficit peaked at $41.3bn in August and has improved for two months, helped by four straight monthly surpluses.",
         blocks=[
             ("img", "t_ca"),
             ("cols", [
                 "Turkey spent $47.2bn on net energy imports in 2025, with Brent averaging $69. In 2026 Brent spot averaged $96.5, about "
                 "40% higher. Our rule of thumb assumes the energy bill moves at 0.75 times the oil price, since gas contracts are "
                 "partly oil-linked and lagged. That gives an extra cost of roughly $14bn for 2026, very close to Ember's independent "
                 "estimate of $14bn. In monthly terms, energy imports went from $5.0bn in February to $6.7bn in September.",
                 "Even so, the current account deficit stayed contained. The 12-month deficit went from $35.4bn in February to a "
                 "peak of $41.3bn in August, then eased to $38.4bn by October. July through October all posted monthly surpluses, "
                 "helped by tourism (arrivals in the first ten months were only about 2% below 2025, and visitors from Iran barely "
                 "fell), and weak domestic demand cutting non-energy imports.",
                 "Strip out gold and energy and the 12-month balance shows a $29.1bn surplus. Turkey's external problem is, as it has "
                 "been for decades, an energy and gold problem.",
             ]),
             ("html", "<div class='box red'><h3>Energy rule of thumb (our model)</h3><ul>"
                      "<li>Every $10/bbl on Brent adds about <b>$5.1bn</b> a year to Turkey's energy bill.</li>"
                      "<li>At $75 Brent in 2027, the energy bill falls by roughly $14bn versus 2026, worth about 1% of GDP.</li></ul></div>"),
         ]),

    # ------------------------------------------------------------------ 11
    dict(tag="Türkiye · Sovereign risk", toc="CDS: the risk premium",
         title="CDS: from a seven-year low to 311bp and back to 280bp",
         dek="Turkey's 5-year CDS started 2026 near 204bp, the lowest since 2018. Each shock of the year left a mark.",
         blocks=[
             ("img", "t_cds"),
             ("cols", [
                 "CDS moved with each event of the year. It fell to about 204bp in January, when Turkey was one of the most "
                 "popular emerging market stories. The war pushed it to 262bp by early March and a 52-week high of 311bp at the start "
                 "of April. Hopes of a US-Iran deal brought it back to 225bp by mid-June and 217bp in late August, the lowest since "
                 "February.",
                 "Then the domestic shock. The fund crisis in September pushed CDS back above 250bp, the global rate scare and AI "
                 "sell-off added more, and by 4 December it was 280bp, a seven-month high. For comparison, at the start of the year "
                 "peers such as Brazil traded around 137bp, South Africa 134bp and Mexico 90bp. Turkey's premium over that group has "
                 "widened again.",
                 "A rating upgrade cycle was one of the bull arguments at the start of the year. That now looks like a 2027 or 2028 "
                 "story at best, conditional on reserves rebuilding.",
             ]),
             ("box", "Context", [
                 "CDS around 280bp is still well below the 700bp seen around the 2023 election. Markets are pricing a difficult period rather than a new crisis.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 12
    dict(tag="Türkiye · Local bonds", toc="Local bonds: the curve speaks",
         title="Local bond yields rose while the policy rate fell",
         dek="The 10-year yield rose from 28.7% to a record 36.7% in November while the policy rate fell. That is a vote on credibility.",
         blocks=[
             ("img", "t_yields"),
             ("cols", [
                 "The benchmark 10-year government bond started 2026 at 28.74%. It hit a record closing high of 36.74% on 18 November "
                 "and touched almost 37% intraday the next day. That is above the 36% policy rate, and the move happened while the "
                 "central bank was cutting. The 2-year benchmark hit 43.5% in May during the war scare and was 41.3% in late November, "
                 "well above the policy rate.",
                 "Three things pushed yields up. Higher inflation expectations, as the forecast kept rising. The fund crisis, which "
                 "forced liquidations of bond holdings. And foreign selling: non-residents sold $463m of government bonds in the week "
                 "to 20 November alone. Meanwhile Turkey's dollar-denominated 10-year Eurobond yielded about 8.1%.",
                 "The shape is the interesting part. A 2-year yield five points above the policy rate says the market does not believe "
                 "the 36% rate reflects the true cost of money, which ties back to the corridor and funding costs. Long-end yields near "
                 "37% say investors want compensation for the risk that disinflation stalls again.",
             ]),
             ("box", "Two ways to read it", [
                 "If our base case is right and inflation falls to around 23% by end-2027, a 37% 10-year yield is a real yield above 10%, which is very attractive for local investors.",
                 "If the bear case hits, those yields go higher still. Duration in TL is the purest bet on the programme's success.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 13
    dict(tag="Türkiye · Equities", toc="BIST 100: the round trip",
         title="BIST 100: a record January, then a weak second half",
         dek="The index rose 13.2% in the first 12 sessions, finished June up 25%, then gave all of it back and more.",
         blocks=[
             ("img", "t_bist_path"),
             ("cols", [
                 "BIST 100 closed 2025 at 11,261.52 after a weak year (+14.5% against 30.9% inflation). January 2026 was the opposite: "
                 "the index rose 13.2% in its first 12 sessions, the most aggressive start since 2001, and was the third best-performing "
                 "market in the world after Venezuela and South Korea at that point. It reached about 14,000 in February, survived the "
                 "war, and closed the first half up 25.4%. In dollar terms that was a 15% gain.",
                 "The second half was brutal. From 30 June to 11 December the index fell 23.7%. The fund crisis in September hit sentiment "
                 "hard because the funds involved had been large holders of small, low free-float stocks. The global AI sell-off and "
                 "rising local bond yields did the rest. On 25 November it closed at 10,655.74, the low of the move, and it was 10,775.95 "
                 "on 11 December.",
                 "Defence names (ASELSAN in particular) and financial leasing and factoring stocks led early in the year. Banks, which "
                 "were supposed to be the big winners from rate cuts, lagged once it became clear the cuts would be slow.",
             ]),
         ]),

    # ------------------------------------------------------------------ 14
    dict(tag="Türkiye · Equities", toc="Real and dollar returns",
         title="BIST 100 returns in TL, real and dollar terms",
         dek="Down 4.3% in lira. Down 19.7% in dollars. Down 25.8% after inflation. Which number you look at decides whether 2026 was bad or terrible.",
         blocks=[
             ("img", "t_bist_three"),
             ("cols", [
                 "In a 30% inflation economy, nominal returns are almost meaningless. We deflate the index by CPI (up 28.94% from "
                 "December 2025 to November 2026) and convert it at the TCMB rate. In real lira terms, a BIST 100 investor has lost about "
                 "a quarter of their purchasing power this year. In dollars, the index went from 262 to 210.",
                 "Compare that with the carry trade on the previous pages: lira cash at the policy rate made 18.3% in dollars. The gap "
                 "between holding Turkish cash and holding Turkish equities in 2026 was close to 40 percentage points. That is extreme, "
                 "but it is not unusual for Turkey in years when real rates are high. Equities do well when real rates are falling, "
                 "and in 2026 they barely fell.",
                 "The valuation case for 2027 is better as a result. In dollar terms the index is back near where it traded in the "
                 "spring of 2025, and if the TCMB restarts cuts in the first quarter as the market expects, banks and domestic cyclicals "
                 "are the obvious beneficiaries.",
             ]),
             ("box", "Note for investors", [
                 "Always look at Turkish assets in real and dollar terms together. The nominal index flatters every year with high inflation and hides most losses.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 15
    dict(tag="Türkiye · Fund crisis", toc="The September fund crisis",
         title="The September fund crisis: 131 funds, about 455,000 investors",
         dek="Redemption defaults at two asset managers in mid-September turned into a run on money market funds worth almost TRY 800bn.",
         blocks=[
             ("img", "t_mmf"),
             ("cols", [
                 "The problems started earlier than September. Since late 2025 regulators had been looking at unusual price moves in "
                 "some low free-float stocks held through hedge funds and money market funds, and on 19 August the Istanbul prosecutor "
                 "opened an investigation. On 15 September Pusula Portföy announced it could not meet redemptions in some funds. The "
                 "next day Tera Portföy reported defaults in its equity fund and its TL money market fund.",
                 "On 17 September the Capital Markets Board (SPK) closed all TEFAS funds of seven asset managers to trading and ordered "
                 "131 funds into liquidation, run by İş Bankası and Ziraat Bankası. The Financial Stability Committee met the same day. "
                 "About 455,000 investors were affected. Money market fund assets fell from TRY 3.58tn on 31 August to TRY 2.80tn on 28 "
                 "September, a drop of about TRY 780bn, or roughly TRY 514bn after adjusting for technical effects.",
                 "The run spilled into other assets. Investors moved into dollars (the dollarisation rate of funds rose to 40.1%), bond "
                 "yields jumped and CDS rose above 250bp. Interim payments to investors started in October, with money market funds "
                 "first in line.",
             ]),
             ("box", "Longer-term effects", [
                 "Money market funds had become the default savings product for Turkish households. A loss of trust there pushes savings back toward dollars and gold, which works against the whole programme.",
                 "Regulatory tightening (new free-float rules, valuation and liquidity limits) is the right response, but it will slow the fund industry's growth in 2027.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 16
    dict(tag="Türkiye · Growth", toc="Growth: slow but steady",
         title="Growth slowed but stayed positive",
         dek="GDP grew 3.0% in Q3 2026, beating the 2.7% consensus. Turkey has now grown for 25 consecutive quarters.",
         blocks=[
             ("img", "t_gdp"),
             ("cols", [
                 "Growth held up better than most other indicators. After 3.7% in 2025, the economy slowed to 2.6% in "
                 "Q1 and 2.2% in Q2 2026 (revised), then picked up to 3.0% in Q3. Quarter on quarter, seasonally adjusted growth was "
                 "0.6%. Nominal GDP in Q3 was $491.8bn.",
                 "The composition is less flattering. Agriculture grew 19% year on year in Q3, recovering from the frost and drought "
                 "damage of 2025, and that alone flattered the headline. Industry grew 1.8%, services 1.4% and construction shrank 2%. "
                 "Household consumption rose 2.9% and contributed 1.9 points of growth, while public consumption added nothing.",
                 "Unemployment edged up to 8.1% in the latest TCMB data with participation slipping to 52.6%. This is the soft landing "
                 "the programme wanted: demand cooling enough to help disinflation without a recession. The risk for 2027 is that "
                 "agriculture's boost fades and manufacturing, where the PMI was in contraction territory over the summer, starts dragging.",
             ]),
             ("box", "2027 growth view", [
                 "We expect 3.0-3.5% in the base case, supported by lower energy costs and the start of rate cuts, with a range of 1-4.5% across our scenarios.",
             ], "red"),
         ]),

    # ------------------------------------------------------------------ 17
    dict(tag="Türkiye · Outlook", toc="Turkey 2027 scenarios",
         title="Turkey 2027: three scenarios with the arithmetic shown",
         dek="We tie the lira forecast to inflation using the same crawling-peg logic that held all year: depreciation equals inflation minus planned real appreciation.",
         blocks=[
             ("table", lambda: T([
                 ["Base: slow grind", "55%", "23%", "30%", "+4%", "60.6", "+18.3%"],
                 ["Bull: peace and credibility", "20%", "19%", "26%", "+6%", "57.5", "+12.3%"],
                 ["Bear: second shock", "25%", "32%", "42%", "-6%", "71.9", "+40.4%"],
                 ["<b>Probability-weighted</b>", "", "<b>24.7%</b>", "", "", "<b>62.8</b>", ""],
             ], ["Scenario", "Prob.", "CPI end-27", "Policy end-27", "Real TRY change", "USD/TRY end-27", "USD/TRY change"],
                 num=("Prob.", "CPI end-27", "Policy end-27", "Real TRY change", "USD/TRY end-27", "USD/TRY change"))),
             ("h2", "Base case (55%): slow grind"),
             ("p", "Oil stays in the $75-90 range, the TCMB restarts cuts in March and takes the policy rate to about 30% by year-end. "
                   "Base effects bring CPI down fast in the first half, but services keep it at around 23% by December, above the 21% "
                   "target. The lira keeps its slow real appreciation of about 4%, which puts USD/TRY near 60.6. Reserves rebuild slowly "
                   "and CDS drifts back toward 230-250bp."),
             ("h2", "Bull case (20%): peace and credibility"),
             ("p", "A durable Iran deal takes Brent into the $60s, cutting Turkey's energy bill by roughly $15-20bn. Inflation falls to "
                   "around 19%, the TCMB can cut to 26%, and foreign inflows return to bonds and equities. This is the scenario where "
                   "BIST 100 has a very good year in dollars and a rating upgrade comes back onto the agenda."),
             ("h2", "Bear case (25%): a second shock"),
             ("p", "A second oil spike, another domestic financial accident, or political pressure for faster cuts breaks the managed "
                   "path. The TCMB hikes to around 42%, the lira loses 6% in real terms, and USD/TRY ends near 72. Inflation stalls "
                   "above 30% for a third year. The 2025 precedent shows the bank will hike hard if it has to; the question is "
                   "whether reserves are deep enough to avoid a disorderly move first."),
             ("p", "<span class='small'>Formula: USD/TRY end-27 = 51.21 × (1 + CPI) / (1 + real appreciation). Code in "
                   "<code>src/analysis/a6_outlook.py</code>. These are scenarios, not predictions or advice.</span>"),
         ]),

    # ------------------------------------------------------------------ 18
    dict(tag="Türkiye · Checklist", toc="What we're watching in Turkey",
         title="Turkey 2027 checklist",
         dek="The indicators we will track every month, with the levels that would move us between scenarios.",
         blocks=[
             ("table", lambda: T([
                 ["January 2027 CPI (m/m)", "Below 3.5%", "Above 5%"],
                 ["3-month annualised CPI", "Below 20%", "Above 30%"],
                 ["Minimum wage increase", "Close to 21% target", "Above 30%"],
                 ["Net reserves ex-swaps", "Back above $20bn", "Negative again"],
                 ["5y CDS", "Below 230bp", "Above 330bp"],
                 ["2y TL bond yield vs policy rate", "Gap below 2pp", "Gap above 6pp"],
                 ["USD/TRY monthly change", "1.0-1.6%", "Above 3% in any month"],
                 ["Brent", "Below $75", "Above $110"],
                 ["Money market fund assets", "Back above TRY 3.5tn", "Further outflows"],
                 ["Foreign flows into GDDS", "Net buying for 3 months", "Net selling for 3 months"],
             ], ["Indicator", "Bull signal", "Bear signal"])),
             ("cols", [
                 "Our overall stance going into 2027 is cautiously constructive. The programme took a hit in 2026 but did not break, "
                 "and several of the things that went wrong (energy, global rates, a one-off fund crisis) are external or can be fixed "
                 "by regulation. The things that did not go wrong (growth, the lira path, the current account) give the TCMB room "
                 "to work with.",
                 "If we had to pick one number, it is January's CPI. A sub-4% January would be the first real sign that indexation "
                 "habits are breaking, and would likely mark the start of a much better year for lira assets.",
             ]),
         ]),
]
