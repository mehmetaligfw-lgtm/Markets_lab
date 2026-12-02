"""Zero curve tools: bootstrapping, interpolation, discount factors and forward rates.

Rates in this module are continuously compounded unless the function name says otherwise.
That is the convention Hull uses, which makes the textbook examples easy to check.
"""

import numpy as np


def bootstrap_zero_curve(maturities, prices, coupons, freq=2, face=100.0):
    """Bootstrap continuously compounded zero rates from bond prices.

    Bonds must be sorted by maturity, and every coupon date of a bond must already be
    covered by an earlier bond (or be interpolated). Coupons are annual rates paid `freq`
    times a year. Bonds with maturity <= 1/freq are treated as zero coupon.
    """
    known_t, known_r = [], []
    for T, P, c in zip(maturities, prices, coupons):
        if c == 0 or T <= 1 / freq + 1e-12:
            cf = face * (1 + c / freq) if c else face
            r = -np.log(P / cf) / T
        else:
            cpn = face * c / freq
            times = np.arange(1, int(round(T * freq)) + 1) / freq
            pv_coupons = 0.0
            for t in times[:-1]:
                r_t = np.interp(t, known_t, known_r)
                pv_coupons += cpn * np.exp(-r_t * t)
            r = -np.log((P - pv_coupons) / (face + cpn)) / T
        known_t.append(T)
        known_r.append(r)
    return np.array(known_t), np.array(known_r)


def zero_rate(t, curve_t, curve_r):
    """Linear interpolation on zero rates, flat outside the range."""
    return np.interp(t, curve_t, curve_r)


def discount_factor(t, curve_t, curve_r):
    return np.exp(-zero_rate(t, curve_t, curve_r) * np.asarray(t))


def forward_rate(t1, t2, curve_t, curve_r):
    """Continuously compounded forward rate between t1 and t2."""
    r1 = zero_rate(t1, curve_t, curve_r)
    r2 = zero_rate(t2, curve_t, curve_r)
    return (r2 * t2 - r1 * t1) / (t2 - t1)


def to_continuous(rate, freq):
    """Convert a rate compounded `freq` times a year to continuous compounding."""
    return freq * np.log(1 + np.asarray(rate) / freq)


def from_continuous(rate, freq):
    return freq * (np.exp(np.asarray(rate) / freq) - 1)


def implied_policy_path(two_year_yield, current_policy_rate, horizon_years=2.0):
    """Very rough read of what a short-dated yield says about the policy rate.

    If the 2y yield is roughly the average expected policy rate over two years (ignoring
    term premium), and the path is linear, then the rate at the end of the horizon is
    2 * yield - current. Returns (average implied rate, implied end rate, change in bp).
    This is a back of the envelope tool, not a proper OIS curve.
    """
    avg = two_year_yield
    end = 2 * avg - current_policy_rate
    return avg, end, (end - current_policy_rate) * 1e4
