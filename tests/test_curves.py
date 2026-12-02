import numpy as np
import pytest

from marketslab import curves


def test_hull_bootstrap_example():
    # Hull, Options Futures and Other Derivatives, Table 4.3 / 4.4
    mats = [0.25, 0.5, 1.0, 1.5, 2.0]
    prices = [97.5, 94.9, 90.0, 96.0, 101.6]
    coupons = [0, 0, 0, 0.08, 0.12]
    t, r = curves.bootstrap_zero_curve(mats, prices, coupons, freq=2)
    expected = [0.10127, 0.10469, 0.10536, 0.10681, 0.10808]
    assert np.allclose(r, expected, atol=2e-5)


def test_forward_rate_consistency():
    t = np.array([1.0, 2.0])
    r = np.array([0.03, 0.04])
    f = curves.forward_rate(1.0, 2.0, t, r)
    # investing 2y at 4% equals 1y at 3% then 1y at the forward
    assert np.exp(0.04 * 2) == pytest.approx(np.exp(0.03) * np.exp(f), rel=1e-12)


def test_compounding_round_trip():
    assert curves.from_continuous(curves.to_continuous(0.05, 2), 2) == pytest.approx(0.05)


def test_implied_policy_path():
    avg, end, change_bp = curves.implied_policy_path(0.0474, 0.04)
    assert end == pytest.approx(0.0548)
    assert change_bp == pytest.approx(148, abs=0.5)
