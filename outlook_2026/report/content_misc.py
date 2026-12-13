"""Cover, contents, executive summary and back matter."""
import csv
from pathlib import Path

from build_helpers import T

TOC_ITEMS = []  # filled by build.py: (title, page, is_section)


def cover(n):
    return """<section class="page cover"><div class="inner">
<div class="brand">Markets Lab · Annual Outlook</div>
<h1>The Year<br/>Everything<br/>Repriced</h1>
<div class="band"></div>
<div class="sub" style="margin-top:14mm">Global markets and Türkiye: 2026 in review, 2027 in view</div>
<div class="meta"><span>Mehmet Ali Arı · Markets Lab</span><span>December 2026</span><span>github.com/mehmetaligfw-lgtm/Markets_lab</span></div>
</div></section>"""


def toc(n):
    rows = ""
    for title, pg, sec in TOC_ITEMS:
        cls = "toc-item sec" if sec else "toc-item"
        rows += f"<div class='{cls}'><span>{title}</span><span>{pg}</span></div>"
    return f"""<section class="page">
<div class="runner"><span><b>Markets Lab</b> · Annual Outlook 2026/27</span><span>Contents</span></div>
<div class="tag">Contents</div><h1>What's inside</h1>
<div class="toc-wrap">{rows}</div>
<div class="folio"><span></span><span>{n}</span></div></section>"""


FRONT = [
    {"raw": cover},
    {"raw": toc},
    dict(tag="Executive summary", toc="Executive summary",
         title="Ten takeaways from 2026",
         dek="Every figure below was either calculated in our own Python code or taken from an official source "
             "listed in the appendix. Sources are listed at the end.",
         blocks=[
             ("kpis", [("3.7%", "US CPI, Nov 2026 (2.7% in Dec 2025)", "o"),
                       ("4.25%", "Fed funds upper bound after two hikes", ""),
                       ("-35%", "Gold, record close to November low", "r"),
                       ("30.1%", "Turkey CPI, Nov 2026", "r")]),
             ("html", "<ol style='padding-left:5mm;margin:0'>"
              "<li><p><b>Oil supply drove the year.</b> The US-Israel war with Iran from 28 February caused the largest oil supply "
              "disruption on record. Physical Brent rose 94% in 25 trading days and was still 42% above its pre-war level 200 days later. "
              "That persistence is the main difference from 1990 and 2022.</p></li>"
              "<li><p><b>Oil explains most of the inflation rebound.</b> Our regression says +10% Brent adds 0.27pp to US CPI a month "
              "later. The 40% rise in average Brent predicts about 1.1pp; actual CPI rose 1.0pp, from 2.7% to 3.7%.</p></li>"
              "<li><p><b>Central banks hiked together.</b> The Fed (twice, to 4.00-4.25%), the ECB (to 2.50%) and the BoJ (to 1.25%) "
              "all tightened. The Fed's dots show two more hikes in 2027. Turkey cut 200bp against the tide.</p></li>"
              "<li><p><b>The dollar recovered.</b> After falling 9% in 2025 our dollar index rose 6.1% in 2026 and about 9% from its "
              "January low. De-dollarisation is real in reserves but slow: 56.7% dollar share in Q2 2026.</p></li>"
              "<li><p><b>US equity valuations imply low long-term returns.</b> CAPE at 38.3 is in the 98th percentile since 1881. Our regression "
              "points to about 0.8% a year real over the next decade, and the excess CAPE yield is just 0.9pp.</p></li>"
              "</ol>"),
             ("box", "Where we differ from the consensus", [
                 "<b>Fewer Fed hikes</b> than the dots: one in 2027, not two, because oil base effects do the work by mid-year.",
                 "<b>Bonds over stocks</b> on a 10-year view for the first time in our framework (5.0% vs 3.3% expected return).",
                 "<b>Turkey</b>: inflation ends 2027 near 23%, above the 21% target, but the lira path holds and real rates stay positive.",
             ], "orange"),
             ("box", "Our 2027 view in brief", [
                 "Base case (50%): inflation stays sticky early in the year and then eases. Bear case (30%): stagflation. Bonds offer their best risk-adjusted return in 15 years, equity returns depend on earnings growth, gold has support from central banks, and for Turkey the January inflation print is the key test.",
             ]),
         ]),
    dict(tag="Executive summary",
         title="Ten takeaways from 2026 (continued)",
         blocks=[
             ("html", "<ol start='6' style='padding-left:5mm;margin:0'>"
              "<li><p><b>AI stocks came under pressure.</b> Hyperscaler capex jumps 77% to about $725bn. November brought "
              "Nvidia's CEO exit, the largest IPO ever (Anthropic, $81.3bn) and an 11.6% S&P 500 correction. History says the 12 months "
              "after a 10% drawdown are a coin flip (median +0.9%).</p></li>"
              "<li><p><b>Gold had its deepest early unwind of the three great peaks.</b> Down 35% from the January record at the "
              "worst point, and 24% on monthly averages nine months in, versus 2% after 1980 and 10% after 2011. Central banks bought "
              "321 tonnes in Q3 as prices fell, the fastest pace in two years.</p></li>"
              "<li><p><b>Turkey's disinflation stalled at 30%.</b> CPI was 30.9% in December 2025 and 30.1% in November 2026. TCMB "
              "raised its year-end forecast four times, from 15-21% to 29.5%. Three-month momentum is down to 24.5%, which is the "
              "hopeful part.</p></li>"
              "<li><p><b>The lira stayed on its managed path, and carry paid.</b> USD/TRY rose 19% but the lira gained about 5% in real terms. Lira "
              "cash at the policy rate returned 18.3% in dollars with no losing month. The price was $78bn of reserves from the "
              "January peak and net reserves ex-swaps near zero.</p></li>"
              "<li><p><b>Turkish equities had a terrible real year.</b> BIST 100 was down 4.3% in lira, 19.7% in dollars and 25.8% "
              "after inflation, after a record January. The September fund crisis (131 funds, about 455,000 investors) was the "
              "turning point.</p></li>"
              "</ol>"),
             ("table", lambda: T([
                 ["Fed funds, end-2027", "4.50-4.75%", "Two hikes in the dots; we think one"],
                 ["US 10y, end-2027", "4.6-5.0%", "Term premium stays high"],
                 ["Brent, 2027", "$75-90", "Fragile standoff, slow Hormuz recovery"],
                 ["Gold, end-2027", "$3,600-4,200", "Central banks set the floor"],
                 ["S&P 500, end-2027", "7,200-7,800", "Earnings up, multiple flat to down"],
                 ["Turkey CPI, end-2027", "23%", "Above the 21% TCMB target"],
                 ["USD/TRY, end-2027", "60.6", "Crawling peg with ~4% real appreciation"],
             ], ["Our base case (50-55%)", "Level", "Why"])),
             ("h2", "How this report was built"),
             ("p", "Every chart in this report was generated by the open-source Python library in our "
                   "<b>Markets_lab</b> GitHub repository. The price series (S&P 500 and Shiller CAPE, gold, Brent, WTI, Henry Hub, VIX, "
                   "the US 10-year yield, US CPI, Fed H.10 exchange rates and World Bank inflation) are pulled from the open datasets "
                   "maintained at github.com/datasets, which mirror FRED, EIA, the Federal Reserve, Cboe, Robert Shiller and the World "
                   "Bank. Turkey-specific data (TÜİK CPI, TCMB rates, reserves and balance of payments, Borsa İstanbul closes, CDS and "
                   "bond yields) is stored point by point in <code>data/curated/curated_2026.csv</code>, each with its source link."),
             ("p", "The library also includes live fetchers for Yahoo Finance, FRED and TCMB EVDS, so anyone can rerun the analysis "
                   "with fresh data. If a number in this report is wrong, the code will show you exactly where it came from."),
         ]),
]


def methodology(n):
    return None


def sources_page(chunk, n, part):
    items = "".join(f"<li><b>{s}</b>: {u}</li>" for s, u in chunk)
    return f"""<section class="page">
<div class="runner"><span><b>Markets Lab</b> · Annual Outlook 2026/27</span><span>Appendix</span></div>
<div class="tag">Appendix · Sources {part}</div><h1>Data sources</h1>
<ul class="src">{items}</ul>
<div class="folio"><span></span><span>{n}</span></div></section>"""


def _sources():
    root = Path(__file__).resolve().parents[1]
    seen, out = set(), []
    with open(root / "data" / "curated" / "curated_2026.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["source"] not in seen:
                seen.add(r["source"])
                out.append((r["series"].replace("_", " "), r["source"]))
    gh = [("S&P 500 / Shiller CAPE", "https://github.com/datasets/s-and-p-500"),
          ("Gold (LBMA monthly)", "https://github.com/datasets/gold-prices"),
          ("Brent, WTI (EIA)", "https://github.com/datasets/oil-prices"),
          ("Henry Hub (EIA)", "https://github.com/datasets/natural-gas"),
          ("VIX (Cboe)", "https://github.com/datasets/finance-vix"),
          ("US 10y (Fed H.15)", "https://github.com/datasets/bond-yields-us-10y"),
          ("US CPI-U (BLS)", "https://github.com/datasets/cpi-us"),
          ("FX (Fed H.10)", "https://github.com/datasets/exchange-rates"),
          ("Inflation (World Bank)", "https://github.com/datasets/inflation"),
          ("Oil shock context", "https://www.iea.org/topics/the-middle-east-and-global-energy-markets"),
          ("Hormuz flows", "https://www.thenationalnews.com/business/energy/2026/08/28/six-months-of-war-leaves-gulf-oil-trapped-between-two-chokepoints/"),
          ("Hormuz transits", "https://arabcenterdc.org/resource/the-iran-war-and-the-end-of-the-us-gulf-oil-for-security-deal/"),
          ("Fed Sep hike", "https://www.cbsnews.com/news/fed-rate-hike-warsh-trump-inflation/"),
          ("Dec SEP", "https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm"),
          ("AI capex", "https://finance.yahoo.com/sectors/technology/articles/hyperscalers-hit-700-billion-2026-111243744.html"),
          ("S&P correction", "https://fortune.com/2026/11/20/sp-500-correction-panic-selling-ai-selloff-nasdaq-2026-gains-bnp-paribas/"),
          ("Nvidia CEO", "https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm"),
          ("Gold selloff", "https://beinsure.com/news/gold-price-crashes-from-record-high/"),
          ("Fund crisis", "https://www.borsagundem.com.tr/fon-krizi-borsadan-ekonomiye-uzanan-etkiler"),
          ("Fund crisis timeline", "https://www.ensonhaber.com/yazarlar/asli-didari/turkiyede-fon-krizi-nasil-basladi-son-durum-ne"),
          ("Energy bill", "https://ember-energy.org/tr/?p=24692"),
          ("Turkey tourism", "https://www.ekonomigazetesi.com/kose-yazisi/turizmde-korkulan-olmadi-savastaki-irandan-gelenler-bile-azalmadi-92890"),
          ("Real effective rate", "https://www.endeks24.com/tl-enflasyondan-arindirilinca-dolar-karsisinda-yuzde-5-degerlendi")]
    return gh + out


def back_pages():
    srcs = _sources()
    k = (len(srcs) + 2) // 3
    pages = [
        dict(tag="Appendix · Methodology", toc="Methodology and data notes",
             title="Methodology, data notes and limitations",
             blocks=[
                 ("cols", [
                     "<b>Repository layout.</b> <code>src/fetch.py</code> downloads data; <code>src/analysis/a1-a7</code> run the "
                     "analyses (macro, equities, gold, geopolitics, Turkey, outlook, cross-asset); <code>src/run_all.py</code> runs "
                     "everything and writes charts, tables and <code>metrics.json</code>; <code>report/build.py</code> turns the "
                     "content files into this PDF with headless Chrome.",
                     "<b>Data layers.</b> Market time series come from open datasets on GitHub (github.com/datasets) that mirror official "
                     "sources. Where a series was not available in machine-readable form inside our build environment (Turkish data, "
                     "event-day closes, central bank decisions), we stored each data point with its source URL in "
                     "<code>data/curated/curated_2026.csv</code>. Anyone can audit or replace them.",
                     "<b>Inflation.</b> US CPI is the non-seasonally adjusted CPI-U index; October 2025 is missing because of the federal "
                     "shutdown, so October 2026 year-on-year cannot be computed. Turkish CPI is TÜİK's official series (2025=100).",
                     "<b>Real rates.</b> US real yields are the 10-year Treasury minus trailing CPI (12-month for gold, 10-year average "
                     "for the excess CAPE yield, following Shiller). Turkish real policy rates use the Fisher formula with the monthly "
                     "average policy rate.",
                     "<b>CAPE regression.</b> Real total return index built from Shiller's real price and real dividends; forward 10-year "
                     "annualised returns from each month-end 1881-2016; OLS on log CAPE. Overlapping windows mean the observations are "
                     "not independent, so the error band is indicative only.",
                     "<b>Dollar index.</b> Equal-weighted geometric average of USD against EUR, JPY, GBP, CHF, CAD and SEK from the Fed's "
                     "H.10 release, January 2020 = 100. It is not the ICE DXY, which is euro-heavy.",
                     "<b>Brent.</b> We use the EIA Europe Brent spot price, which traded well above front-month futures for much of the "
                     "war. Where we quote futures, we say so.",
                     "<b>Carry trade.</b> Simple accrual at the TCMB policy rate converted at month-end USD/TRY; USD leg at the Fed "
                     "target midpoint. No costs, taxes, leverage or deposit spreads.",
                     "<b>BIST 100.</b> Some intermediate points (16 Jan, 30 Jun) are derived from reported percentage moves rather than "
                     "official closes; they are flagged in the data file.",
                     "<b>Scenarios.</b> Probabilities and ranges are Markets Lab judgement. They are there to make our assumptions "
                     "explicit, not to predict prices.",
                 ]),
                 ("box", "Reproduce everything in three commands", [
                     "<code>pip install -r requirements.txt</code>",
                     "<code>python -m src.fetch</code> (add <code>--live</code> for Yahoo, FRED and EVDS if you have access and keys)",
                     "<code>python -m src.run_all</code> then <code>python report/build.py</code>",
                 ]),
             ]),
        {"raw": lambda n: sources_page(srcs[:k], n, "(1/3)"), "toc": "Sources"},
        {"raw": lambda n: sources_page(srcs[k:2 * k], n, "(2/3)")},
        {"raw": lambda n: sources_page(srcs[2 * k:], n, "(3/3)")},
        dict(tag="Disclaimer", title="Important information",
             blocks=[
                 ("p", "This report is an independent research and educational project by Mehmet Ali Arı under the Markets Lab name. "
                       "It is not affiliated with, endorsed by or produced for any bank, asset manager or rating agency. References to "
                       "the formats of other publications describe a style only."),
                 ("p", "Nothing in this document is investment advice, a recommendation or an offer to buy or sell any security, "
                       "currency or other financial instrument. Scenario probabilities, return assumptions and views are opinions "
                       "based on the data available on the date of writing and may change without notice. Past performance is not a "
                       "guide to future returns. Carry trades, emerging market assets and leveraged positions can lose money quickly."),
                 ("p", "Data comes from the public sources listed in the appendix and the open datasets referenced in the code. "
                       "We have tried to check every figure against its source, but errors are possible. The full code and data are "
                       "published so that readers can verify and correct them."),
                 ("p", "Data as of 11 December 2026 unless otherwise stated. Published December 2026."),
                 ("html", "<div style='margin-top:30mm;font-family:Gelasio,serif;font-size:16pt;color:#0B2545'>Markets Lab</div>"
                          "<div class='small'>github.com/mehmetaligfw-lgtm/Markets_lab · Comments and corrections welcome via GitHub issues.</div>"),
             ]),
    ]
    return pages


BACK = back_pages()
