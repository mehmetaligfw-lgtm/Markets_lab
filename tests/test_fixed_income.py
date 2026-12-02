import pytest

from marketslab import fixed_income as fi


def test_par_bond_prices_at_100():
    # a bond whose coupon equals its yield trades at par
    assert fi.bond_price(0.05, 10, 0.05, freq=2) == pytest.approx(100.0, abs=1e-9)


def test_yield_round_trip():
    p = fi.bond_price(0.045, 7, 0.052, freq=2)
    assert fi.yield_to_maturity(p, 0.045, 7, freq=2) == pytest.approx(0.052, abs=1e-10)


def test_zero_coupon_duration_equals_maturity():
    # with an (almost) zero coupon the Macaulay duration is the maturity
    assert fi.macaulay_duration(1e-12, 5, 0.04, freq=2) == pytest.approx(5.0, abs=1e-6)


def test_textbook_duration():
    # Fabozzi style example: 5 year 9% semiannual bond at a 9% yield,
    # Macaulay duration 4.13 years, modified duration 3.96
    assert fi.macaulay_duration(0.09, 5, 0.09) == pytest.approx(4.13, abs=0.01)
    assert fi.modified_duration(0.09, 5, 0.09) == pytest.approx(3.96, abs=0.01)


def test_dv01_matches_duration():
    p = fi.bond_price(0.04, 2, 0.047)
    md = fi.modified_duration(0.04, 2, 0.047)
    assert fi.dv01(0.04, 2, 0.047) == pytest.approx(p * md * 0.0001, rel=1e-4)


def test_duration_convexity_estimate_is_close():
    base = fi.bond_price(0.06, 10, 0.06)
    shocked = fi.bond_price(0.06, 10, 0.07)
    est = fi.price_change_estimate(0.06, 10, 0.06, 0.01)
    assert est == pytest.approx(shocked - base, abs=0.05)
