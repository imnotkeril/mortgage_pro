import pytest

from backend.core.calculators import (
    calculate_annuity_payment,
    calculate_total_interest,
    calculate_total_payments,
    generate_payment_schedule,
)
from backend.core.forecast import forecast_property_value
from backend.core.currency import convert_currency


def test_annuity_payment_known_value():
    assert calculate_annuity_payment(300000, 6, 30) == pytest.approx(1798.65, abs=0.01)


def test_annuity_zero_rate():
    assert calculate_annuity_payment(120000, 0, 10) == pytest.approx(1000.0)


@pytest.mark.parametrize('payment_type', ['annuity', 'differentiated'])
def test_schedule_pays_off_loan(payment_type):
    df = generate_payment_schedule(300000, 6, 20, payment_type)
    assert len(df) == 240
    assert df['principal'].sum() == pytest.approx(300000, rel=1e-9)
    assert df.iloc[-1]['remaining_loan'] == pytest.approx(0, abs=1e-6)
    assert calculate_total_payments(df) == pytest.approx(300000 + calculate_total_interest(df))


def test_differentiated_first_payment_higher_than_last():
    df = generate_payment_schedule(100000, 5, 10, 'differentiated')
    assert df.iloc[0]['payment'] > df.iloc[-1]['payment']


@pytest.mark.parametrize('model', ['linear', 'exponential', 'ml'])
def test_forecast_models_and_determinism(model):
    a = forecast_property_value(400000, 3, 5, model=model)
    b = forecast_property_value(400000, 3, 5, model=model)
    assert len(a) == 60
    assert a['nominal_value'].tolist() == b['nominal_value'].tolist()


def test_convert_currency():
    assert convert_currency(100, 'USD', 'USD') == 100
    assert convert_currency(100, 'USD', 'EUR') == pytest.approx(85)
    with pytest.raises(ValueError):
        convert_currency(100, 'USD', 'GBP')


def test_chatbot_error_does_not_leak_details(monkeypatch):
    from backend.core.ai.chatbot import MortgageAdvisorChatbot

    bot = MortgageAdvisorChatbot(api_key='sk-test-secret-value')

    def boom(*args, **kwargs):
        raise RuntimeError('Incorrect API key provided: sk-test-secret-value')

    monkeypatch.setattr(bot.client.chat.completions, 'create', boom)
    reply = bot.chat('hello')
    assert 'sk-test' not in reply
