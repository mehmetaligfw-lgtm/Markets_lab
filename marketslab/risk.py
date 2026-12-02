"""Market risk: returns, VaR, expected shortfall, stress tests.

VaR and ES are returned as positive numbers (a loss of 1.2m shows up as 1.2m).
"""

import numpy as np
import pandas as pd
from scipy.stats import norm


def log_returns(prices):
    return np.log(prices / prices.shift(1)).dropna(how="all")


def simple_returns(prices):
    return prices.pct_change(fill_method=None).dropna(how="all")


def annualised_vol(returns, periods=252):
    return returns.std() * np.sqrt(periods)


def historical_var(pnl, level=0.99):
    """Loss that was only exceeded (1 - level) of the time in the sample."""
    pnl = np.asarray(pd.Series(pnl).dropna())
    return float(-np.quantile(pnl, 1 - level))


def expected_shortfall(pnl, level=0.99):
    """Average loss on the days that were worse than the VaR."""
    pnl = np.asarray(pd.Series(pnl).dropna())
    cutoff = np.quantile(pnl, 1 - level)
    return float(-pnl[pnl <= cutoff].mean())


def parametric_var(positions, cov, level=0.99, horizon_days=1):
    """Variance-covariance VaR for a vector of position values and a daily return covariance."""
    w = np.asarray(positions, dtype=float)
    sigma = np.sqrt(w @ np.asarray(cov) @ w)
    return float(norm.ppf(level) * sigma * np.sqrt(horizon_days))


def component_var(positions, cov, level=0.99):
    """How much each position contributes to parametric VaR. Components add up to the total."""
    w = np.asarray(positions, dtype=float)
    cov = np.asarray(cov)
    sigma = np.sqrt(w @ cov @ w)
    marginal = cov @ w / sigma
    return norm.ppf(level) * w * marginal


def portfolio_pnl(exposures, returns):
    """Daily P&L of a book. `exposures` maps column name to money exposure per 1.0 return."""
    cols = list(exposures)
    r = returns[cols].dropna()
    return r.mul(pd.Series(exposures)).sum(axis=1)


def stress_test(exposures, shocks):
    """P&L under named scenarios. `shocks` is {scenario: {factor: return}}."""
    out = {}
    for name, shock in shocks.items():
        out[name] = sum(exposures.get(k, 0.0) * v for k, v in shock.items())
    return pd.Series(out)


def worst_window(returns, window_days):
    """Worst cumulative move over any rolling window, useful to pick stress dates."""
    cum = np.log1p(returns).rolling(window_days).sum()
    return cum.idxmin(), float(np.expm1(cum.min()))


def kupiec_breaches(pnl, var_series):
    """Count days where the loss was bigger than the VaR (a basic backtest)."""
    aligned = pd.concat([pnl, var_series], axis=1).dropna()
    breaches = aligned.iloc[:, 0] < -aligned.iloc[:, 1]
    return int(breaches.sum()), len(aligned)


def simulate_gbm(s0, mu, sigma, T, steps, n_paths, seed=7):
    """Geometric Brownian motion paths (rows = paths). Used for the fuel bill simulation."""
    rng = np.random.default_rng(seed)
    dt = T / steps
    z = rng.standard_normal((n_paths, steps))
    log_paths = np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z, axis=1)
    return s0 * np.exp(log_paths)
