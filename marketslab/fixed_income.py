"""Bond math: price, yield, duration, convexity and DV01.

Conventions used here (kept simple on purpose):
- Yields are quoted as annual rates compounded `freq` times a year (freq=2 for US Treasuries).
- Settlement is on a coupon date, so there is no accrued interest to deal with.
- Face value defaults to 100.
"""

import numpy as np
from scipy.optimize import brentq


def cash_flows(coupon_rate, maturity, freq=2, face=100.0):
    """Return (times in years, cash flows) for a plain fixed coupon bond."""
    n = int(round(maturity * freq))
    if n < 1:
        raise ValueError("maturity must be at least one coupon period")
    times = np.arange(1, n + 1) / freq
    cfs = np.full(n, face * coupon_rate / freq)
    cfs[-1] += face
    return times, cfs


def bond_price(coupon_rate, maturity, ytm, freq=2, face=100.0):
    """Price of a bond given its yield to maturity."""
    times, cfs = cash_flows(coupon_rate, maturity, freq, face)
    discount = (1 + ytm / freq) ** (-times * freq)
    return float(np.sum(cfs * discount))


def yield_to_maturity(price, coupon_rate, maturity, freq=2, face=100.0):
    """Solve for the yield that matches the given price (root finding with Brent's method)."""
    def f(y):
        return bond_price(coupon_rate, maturity, y, freq, face) - price

    return brentq(f, -0.99 * freq, 10.0)


def macaulay_duration(coupon_rate, maturity, ytm, freq=2, face=100.0):
    """Weighted average time to receive the cash flows, in years."""
    times, cfs = cash_flows(coupon_rate, maturity, freq, face)
    pv = cfs * (1 + ytm / freq) ** (-times * freq)
    return float(np.sum(times * pv) / np.sum(pv))


def modified_duration(coupon_rate, maturity, ytm, freq=2, face=100.0):
    """Percent price change for a 1.00 (100%) change in yield, with the sign flipped."""
    return macaulay_duration(coupon_rate, maturity, ytm, freq, face) / (1 + ytm / freq)


def convexity(coupon_rate, maturity, ytm, freq=2, face=100.0):
    """Second order price sensitivity to yield (in years squared)."""
    times, cfs = cash_flows(coupon_rate, maturity, freq, face)
    k = times * freq
    pv = cfs * (1 + ytm / freq) ** (-k)
    price = np.sum(pv)
    return float(np.sum(pv * k * (k + 1)) / (price * freq**2 * (1 + ytm / freq) ** 2))


def dv01(coupon_rate, maturity, ytm, freq=2, face=100.0):
    """Price change for a 1 basis point fall in yield (per `face` of notional)."""
    up = bond_price(coupon_rate, maturity, ytm + 0.0001, freq, face)
    down = bond_price(coupon_rate, maturity, ytm - 0.0001, freq, face)
    return (down - up) / 2


def price_change_estimate(coupon_rate, maturity, ytm, dy, freq=2, face=100.0):
    """Duration + convexity estimate of the price change for a yield move `dy` (decimal)."""
    p = bond_price(coupon_rate, maturity, ytm, freq, face)
    md = modified_duration(coupon_rate, maturity, ytm, freq, face)
    cx = convexity(coupon_rate, maturity, ytm, freq, face)
    return p * (-md * dy + 0.5 * cx * dy**2)
