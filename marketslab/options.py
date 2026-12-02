"""Option pricing: Black-Scholes, Black-76 (futures/commodities) and Garman-Kohlhagen (FX).

All three are the same formula with a different carry term, so they share one core function.
Time is in years, rates and vols are annual decimals, rates are continuously compounded.
"""

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm


def _generalised_bs(S, K, T, r, b, sigma, kind="call"):
    """Generalised Black-Scholes. b is the cost of carry.

    b = r          -> Black-Scholes on a non dividend stock
    b = 0          -> Black-76 on a futures/forward price
    b = r_d - r_f  -> Garman-Kohlhagen for FX
    """
    if T <= 0:
        return max(S - K, 0.0) if kind == "call" else max(K - S, 0.0)
    vol_t = sigma * np.sqrt(T)
    d1 = (np.log(S / K) + (b + 0.5 * sigma**2) * T) / vol_t
    d2 = d1 - vol_t
    carry = np.exp((b - r) * T)
    disc = np.exp(-r * T)
    if kind == "call":
        return S * carry * norm.cdf(d1) - K * disc * norm.cdf(d2)
    if kind == "put":
        return K * disc * norm.cdf(-d2) - S * carry * norm.cdf(-d1)
    raise ValueError("kind must be 'call' or 'put'")


def black_scholes(S, K, T, r, sigma, kind="call", q=0.0):
    return _generalised_bs(S, K, T, r, r - q, sigma, kind)


def black76(F, K, T, r, sigma, kind="call"):
    """Option on a futures or forward price F (used for oil and jet fuel)."""
    return _generalised_bs(F, K, T, r, 0.0, sigma, kind)


def garman_kohlhagen(S, K, T, r_dom, r_for, sigma, kind="call"):
    """FX option. For USD/TRY a 'call' is a USD call / TRY put, r_dom is the TRY rate."""
    return _generalised_bs(S, K, T, r_dom, r_dom - r_for, sigma, kind)


def greeks(S, K, T, r, sigma, kind="call", b=None):
    """Delta, gamma, vega (per 1 vol point) and theta (per day) by finite differences.

    Finite differences are a bit slower than closed forms but easy to read and to check.
    """
    b = r if b is None else b
    p = lambda s=S, t=T, v=sigma: _generalised_bs(s, K, t, r, b, v, kind)
    h = S * 1e-4
    delta = (p(s=S + h) - p(s=S - h)) / (2 * h)
    gamma = (p(s=S + h) - 2 * p() + p(s=S - h)) / h**2
    vega = (p(v=sigma + 1e-4) - p(v=sigma - 1e-4)) / 2e-4 / 100
    theta = (p(t=max(T - 1 / 365, 1e-8)) - p()) if T > 1 / 365 else 0.0
    return dict(price=p(), delta=delta, gamma=gamma, vega=vega, theta=theta)


def implied_vol(price, S, K, T, r, kind="call", b=None):
    b = r if b is None else b
    f = lambda v: _generalised_bs(S, K, T, r, b, v, kind) - price
    return brentq(f, 1e-4, 5.0)


def collar_strikes_zero_cost(F, T, r, sigma, cap_strike, lo=None, hi=None):
    """Find the put strike that makes a collar (buy call at cap_strike, sell put) cost zero.

    Used for the jet fuel hedge: the airline buys a cap and pays for it by selling a floor.
    """
    call = black76(F, cap_strike, T, r, sigma, "call")
    lo = lo or F * 0.3
    hi = hi or cap_strike
    f = lambda k: black76(F, k, T, r, sigma, "put") - call
    return brentq(f, lo, hi)
