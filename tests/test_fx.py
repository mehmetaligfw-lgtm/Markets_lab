import pandas as pd
import pytest

from marketslab import fx


def test_forward_simple_interest():
    # 1y USD/TRY with TRY at 36% and USD at 4%
    f = fx.forward_rate(50.0, 0.36, 0.04, 1.0)
    assert f == pytest.approx(50.0 * 1.36 / 1.04)


def test_carry_zero_at_forward():
    s0 = 50.0
    fwd = fx.breakeven_spot(s0, 0.36, 0.04, 0.25)
    assert fx.carry_return(s0, fwd, 0.36, 0.04, 0.25) == pytest.approx(0.0, abs=1e-12)


def test_carry_positive_if_spot_unchanged():
    assert fx.carry_return(50, 50, 0.36, 0.04, 0.25) == pytest.approx(0.08, abs=1e-12)


def test_breakeven_depreciation():
    assert fx.breakeven_depreciation(0.36, 0.04) == pytest.approx(1.36 / 1.04 - 1)


def test_hedge_pnl_sign():
    # importer buys USD forward at 52, spot ends at 55 -> hedge made 3 TRY per USD
    assert fx.forward_hedge_pnl(52, 55, 1, "buy") == pytest.approx(3)
    assert fx.forward_hedge_pnl(52, 55, 1, "sell") == pytest.approx(-3)


def test_rolling_backtest_runs():
    idx = pd.date_range("2025-01-01", periods=200, freq="D")
    # spot drifts up about 4.5% per quarter while the forward premium is about 8.8%
    spot = pd.Series(40 + 0.02 * pd.RangeIndex(200), index=idx)
    r = pd.Series(0.40, index=idx)
    u = pd.Series(0.04, index=idx)
    bt = fx.rolling_forward_hedge(spot, r, u, 90, "buy")
    assert len(bt) == 2
    # spot rose slower than the forward premium, so buying forward lost money
    assert (bt.hedge_gain < 0).all()
