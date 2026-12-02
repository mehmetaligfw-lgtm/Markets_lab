import numpy as np
import pytest

from marketslab import options as op


def test_hull_black_scholes_example():
    # Hull Example 15.6: S=42, K=40, r=10%, sigma=20%, T=0.5
    assert op.black_scholes(42, 40, 0.5, 0.10, 0.20, "call") == pytest.approx(4.76, abs=0.01)
    assert op.black_scholes(42, 40, 0.5, 0.10, 0.20, "put") == pytest.approx(0.81, abs=0.01)


def test_put_call_parity_gk():
    S, K, T, rd, rf, v = 50.8, 55.0, 0.5, 0.36, 0.04, 0.12
    c = op.garman_kohlhagen(S, K, T, rd, rf, v, "call")
    p = op.garman_kohlhagen(S, K, T, rd, rf, v, "put")
    assert c - p == pytest.approx(S * np.exp(-rf * T) - K * np.exp(-rd * T), abs=1e-10)


def test_black76_parity():
    F, K, T, r, v = 3.4, 3.6, 1.0, 0.04, 0.45
    c = op.black76(F, K, T, r, v, "call")
    p = op.black76(F, K, T, r, v, "put")
    assert c - p == pytest.approx(np.exp(-r * T) * (F - K), abs=1e-12)


def test_greeks_signs():
    g = op.greeks(100, 100, 1, 0.03, 0.2, "call")
    assert 0.5 < g["delta"] < 0.7
    assert g["gamma"] > 0 and g["vega"] > 0 and g["theta"] < 0


def test_implied_vol_round_trip():
    price = op.black_scholes(100, 105, 0.75, 0.04, 0.27, "call")
    assert op.implied_vol(price, 100, 105, 0.75, 0.04, "call") == pytest.approx(0.27, abs=1e-8)


def test_zero_cost_collar():
    F, T, r, v = 3.4, 1.0, 0.04, 0.45
    k_put = op.collar_strikes_zero_cost(F, T, r, v, cap_strike=4.0)
    assert k_put < F
    call = op.black76(F, 4.0, T, r, v, "call")
    put = op.black76(F, k_put, T, r, v, "put")
    assert call == pytest.approx(put, abs=1e-9)
