"""FX forwards and carry.

Quotes follow market style: spot S is the price of 1 unit of the base currency in the
quote currency (USD/TRY = 50.85 means 1 USD costs 50.85 TRY).
Rates are simple annual rates (money market style, ACT/360 is ignored for clarity).
"""

import numpy as np


def forward_rate(spot, r_quote, r_base, t):
    """Covered interest parity forward with simple interest.

    F = S * (1 + r_quote * t) / (1 + r_base * t)
    For USD/TRY: r_quote is the TRY rate, r_base is the USD rate.
    """
    return spot * (1 + r_quote * t) / (1 + r_base * t)


def forward_points(spot, r_quote, r_base, t):
    return forward_rate(spot, r_quote, r_base, t) - spot


def annualised_forward_premium(spot, forward, t):
    """How much more expensive the base currency is in the forward, per year (simple)."""
    return (forward / spot - 1) / t


def carry_return(spot_start, spot_end, r_high, r_low, t):
    """Return of being long the high yielder (quote currency) funded in the low yielder.

    Example: long TRY / short USD. You borrow 1 USD, sell it at spot_start for TRY,
    earn r_high on the TRY, then buy USD back at spot_end and repay 1 * (1 + r_low * t).
    Result is in USD per 1 USD borrowed.
    """
    usd_back = spot_start * (1 + r_high * t) / spot_end
    return usd_back - (1 + r_low * t)


def breakeven_spot(spot_start, r_high, r_low, t):
    """Spot level at which the carry trade makes zero. Equal to the forward rate."""
    return forward_rate(spot_start, r_high, r_low, t)


def breakeven_depreciation(r_high, r_low, t=1.0):
    """How much the high yielder can weaken (in %) before the carry is wiped out."""
    return (1 + r_high * t) / (1 + r_low * t) - 1


def forward_hedge_pnl(forward, spot_at_maturity, notional_base, side="buy"):
    """P&L in quote currency of a forward on `notional_base` units of the base currency.

    side="buy": you buy base at `forward` (e.g. an importer buying USD).
    side="sell": you sell base at `forward` (e.g. an exporter selling USD).
    """
    sign = 1 if side == "buy" else -1
    return sign * (spot_at_maturity - forward) * notional_base


def rolling_forward_hedge(spot, r_quote, r_base, tenor_days, side="buy"):
    """Backtest of rolling a forward of `tenor_days` calendar days on a daily spot series.

    spot, r_quote, r_base are aligned pandas Series indexed by date (rates in decimals).
    Returns a DataFrame with the forward struck at each roll date and the spot at expiry,
    plus the hedge gain per 1 unit of base currency.
    """
    import pandas as pd

    rows = []
    dates = spot.index
    start = dates[0]
    while True:
        end_target = start + pd.Timedelta(days=tenor_days)
        after = dates[dates >= end_target]
        if len(after) == 0:
            break
        end = after[0]
        t = (end - start).days / 365
        fwd = forward_rate(spot[start], r_quote[start], r_base[start], t)
        gain = forward_hedge_pnl(fwd, spot[end], 1.0, side)
        rows.append(dict(start=start, end=end, spot_start=spot[start], forward=fwd,
                         spot_end=spot[end], hedge_gain=gain,
                         fwd_premium_pct=(fwd / spot[start] - 1) * 100,
                         realised_move_pct=(spot[end] / spot[start] - 1) * 100))
        start = end
    return pd.DataFrame(rows)


def ndf_settlement(fixing, contract_rate, notional_base):
    """Cash settlement of a non deliverable forward, paid in the base currency.

    Positive means the buyer of the base currency receives money.
    """
    return notional_base * (fixing - contract_rate) / fixing


def real_exchange_rate_index(spot, cpi_quote, cpi_base):
    """Simple real exchange rate index. A falling number means the quote currency got
    more expensive in real terms (real appreciation of e.g. TRY)."""
    return np.asarray(spot) * np.asarray(cpi_base) / np.asarray(cpi_quote)
