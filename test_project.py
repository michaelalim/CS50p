import pytest
from project import to_decimal, monthly_amortization, future_value, breakdown


def test_to_decimal():
    assert to_decimal("1%") == 0.01
    assert to_decimal("100%") == 1
    assert to_decimal("12%") == 0.12
    with pytest.raises(ValueError):
        to_decimal("-1%")
    with pytest.raises(ValueError):
        to_decimal("1")


def test_future_value():
    assert future_value(1000, 0.01, 12) == pytest.approx(1126.83, abs=1)
    assert future_value(10, 0.12, 24) == pytest.approx(151.89, abs=1)


def test_monthly_amortization():
    assert monthly_amortization(1000, 0.01, 12) == pytest.approx(93.90, abs=1)
    assert monthly_amortization(10, 0.12, 24) == pytest.approx(6.33, abs=1)


def test_breakdown():
    p, i = breakdown(100.10, 1126.83, 0.01)
    assert p == pytest.approx(88.83, abs=1)
    assert i == pytest.approx(11.27, abs=1)

    p, i = breakdown(100.10, 1038, 0.01)
    assert p == pytest.approx(89.72, abs=1)
    assert i == pytest.approx(10.38, abs=1)

    p, i = breakdown(20.15, 151.89, 0.12)
    assert p == pytest.approx(1.92, abs=1)
    assert i == pytest.approx(18.23, abs=1)

    p, i = breakdown(20.15, 149.97, 0.12)
    assert p == pytest.approx(2.15, abs=1)
    assert i == pytest.approx(18, abs=1)
