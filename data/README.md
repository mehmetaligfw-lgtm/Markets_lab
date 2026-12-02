# Data

Snapshot pulled on 2 December 2026. Daily closes from 1 Dec 2023.

| File | Series | Source |
|---|---|---|
| `raw/fred_daily.csv` | DGS2 (US 2y Treasury, %), DEXUSEU (USD per EUR), DCOILBRENTEU (Brent, $/bbl), DJFUELUSGULF (US Gulf Coast jet fuel, $/gal) | FRED, St. Louis Fed |
| `raw/yahoo_daily.csv` | USD/TRY (TRY=X), EUR/TRY, EUR/USD, gold futures (GC=F), THYAO.IS, MRT, BIST 100, US 3m bill (^IRX) | Yahoo Finance chart API |
| `policy_rates.csv` | TCMB one week repo rate, Fed funds upper bound, by decision date | TCMB and Federal Reserve press releases |

Notes
* Long format in the Yahoo file: `date, symbol, close`. `marketslab.data.load_market_data()` turns everything into one wide daily table and forward fills holiday gaps up to 3 days.
* Gold is the front month COMEX future, not spot.
* Policy rates are used as a proxy for money market rates when pricing forwards. Real NDF points and deposit rates differ.
* To refresh: `marketslab.data.refresh_yahoo(...)` and `refresh_fred(...)` (need `yfinance` and internet).
