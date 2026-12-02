import pytest
from src.converter import convert_currency

SAMPLE_RATES = {
    "UAH": 1.0,
    "USD": 40.0,
    "EUR": 44.0,
}


def test_convert_usd_to_uah():
    assert convert_currency(10, "USD", "UAH", SAMPLE_RATES) == 400.0


def test_convert_uah_to_usd():
    assert convert_currency(200, "UAH", "USD", SAMPLE_RATES) == 5.0


def test_convert_cross_currency():
    # 10 * 44 = 440 UAH -> 440 / 40 = 11.0 USD
    assert convert_currency(10, "EUR", "USD", SAMPLE_RATES) == 11.0


def test_convert_same_currency():
    assert convert_currency(123.456, "usd", "USD", SAMPLE_RATES) == 123.46


def test_convert_negative_amount_raises():
    with pytest.raises(ValueError):
        convert_currency(-5, "USD", "UAH", SAMPLE_RATES)


def test_convert_unknown_currency_raises():
    with pytest.raises(KeyError):
        convert_currency(10, "XYZ", "UAH", SAMPLE_RATES)