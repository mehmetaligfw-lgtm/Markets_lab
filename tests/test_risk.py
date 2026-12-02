import numpy as np
import pandas as pd
import pytest
from scipy.stats import norm

from marketslab import risk


def test_parametric_var_single_asset():
    # 1m position, 1% daily vol, 99% -> about 23.3k
    var = risk.parametric_var([1_000_000], [[0.01**2]], level=0.99)
    assert var == pytest.approx(1_000_000 * 0.01 * norm.ppf(0.99))


def test_component_var_adds_up():
    pos = [1e6, -5e5, 2e5]
    cov = np.array([[1e-4, 2e-5, 0], [2e-5, 4e-4, 1e-5], [0, 1e-5, 9e-5]])
    total = risk.parametric_var(pos, cov)
    assert risk.component_var(pos, cov).sum() == pytest.approx(total)


def test_historical_var_and_es_on_normal_sample():
    rng = np.random.default_rng(0)
    pnl = rng.normal(0, 1, 200_000)
    assert risk.historical_var(pnl, 0.99) == pytest.approx(norm.ppf(0.99), abs=0.02)
    # ES of a standard normal at 99% is pdf(z)/(1-0.99)
    assert risk.expected_shortfall(pnl, 0.99) == pytest.approx(norm.pdf(norm.ppf(0.99)) / 0.01, abs=0.03)


def test_stress_test():
    out = risk.stress_test({"a": 100, "b": -50}, {"shock": {"a": -0.1, "b": 0.2}})
    assert out["shock"] == pytest.approx(-20)


def test_gbm_mean():
    paths = risk.simulate_gbm(100, 0.0, 0.3, 1.0, 12, 50_000)
    assert paths[:, -1].mean() == pytest.approx(100, rel=0.01)


def test_portfolio_pnl():
    r = pd.DataFrame({"x": [0.01, -0.02], "y": [0.0, 0.01]})
    pnl = risk.portfolio_pnl({"x": 100, "y": 200}, r)
    assert list(pnl) == pytest.approx([1.0, 0.0])
