import pytest

CALC = {'loanAmount': 300000, 'interestRate': 6, 'loanTermYears': 30}


def post(client, url, body):
    return client.post(url, json=body)


def test_home(client):
    assert client.get('/').status_code == 200


def test_calculate_ok(client):
    r = post(client, '/api/calculate', CALC)
    assert r.status_code == 200
    body = r.get_json()
    assert len(body['schedule']) == 360
    assert body['totalInterest'] > 0


def test_calculate_zero_rate_allowed(client):
    r = post(client, '/api/calculate', {**CALC, 'interestRate': 0})
    assert r.status_code == 200
    assert r.get_json()['totalInterest'] == pytest.approx(0)


@pytest.mark.parametrize('body', [{}, {'loanAmount': 1}, {**CALC, 'loanAmount': None}])
def test_calculate_missing_params(client, body):
    assert post(client, '/api/calculate', body).status_code == 400


def test_calculate_wrong_types_is_400_not_500(client):
    r = post(client, '/api/calculate', {**CALC, 'loanAmount': 'abc'})
    assert r.status_code == 400
    assert 'Traceback' not in r.get_data(as_text=True)


def test_calculate_invalid_json(client):
    r = client.post('/api/calculate', data='not json', content_type='application/json')
    assert r.status_code == 400


def test_term_limit(client):
    assert post(client, '/api/calculate', {**CALC, 'loanTermYears': 100000}).status_code == 400


def test_body_size_limit(client):
    r = client.post('/api/calculate', data='x' * (2 * 1024 * 1024), content_type='application/json')
    assert r.status_code == 413


def test_forecast(client):
    r = post(client, '/api/forecast', {'initialValue': 400000, 'growthRate': 0, 'years': 2})
    assert r.status_code == 200
    assert len(r.get_json()['forecast']) == 24


def test_compare_zero_growth_allowed(client):
    r = post(client, '/api/compare', {
        'propertyValue': 400000, 'downPayment': 80000, 'interestRate': 6, 'loanTermYears': 30,
        'monthlyRent': 2000, 'rentGrowthRate': 0, 'propertyGrowthRate': 3,
        'maintenanceCostPercent': 1, 'propertyTaxPercent': 1})
    assert r.status_code == 200


def test_currency(client):
    r = post(client, '/api/currency', {**CALC, 'baseCurrency': 'USD', 'targetCurrencies': ['EUR', 'JPY']})
    assert r.status_code == 200


def test_currency_unsupported_is_400(client):
    r = post(client, '/api/currency', {**CALC, 'baseCurrency': 'USD', 'targetCurrencies': ['GBP']})
    assert r.status_code == 400


def test_scenarios(client):
    assert post(client, '/api/scenarios/early_repayment', {
        **CALC, 'earlyPayments': [{'month': 12, 'amount': 10000, 'type': 'reduce_term'}]}).status_code == 200
    assert post(client, '/api/scenarios/restructuring', {
        'loanAmount': 300000, 'originalInterestRate': 6, 'originalTermYears': 30, 'monthsPaid': 24,
        'newInterestRate': 5, 'newTermYears': 25}).status_code == 200
    assert post(client, '/api/scenarios/insurance', {
        **CALC, 'insuranceRate': 0.5, 'insuranceTermYears': 10}).status_code == 200
    assert post(client, '/api/scenarios/central_bank_rate', {
        'loanAmount': 300000, 'baseInterestRate': 6, 'loanTermYears': 30, 'centralBankRate': 4,
        'margin': 2, 'predictedCbRates': [{'month': 12, 'rate': 5.5}]}).status_code == 200


def test_ai_unavailable_without_key(client, monkeypatch):
    import backend.api.app as app_module
    monkeypatch.setattr(app_module, 'OPENAI_API_KEY', '')
    r = post(client, '/api/ai/chat', {'message': 'hi'})
    assert r.status_code == 503


def test_ai_validation(client, monkeypatch):
    import backend.api.app as app_module
    monkeypatch.setattr(app_module, 'OPENAI_API_KEY', 'test')
    assert post(client, '/api/ai/chat', {}).status_code == 400


def test_cors_restricted(client):
    r = client.options('/api/calculate', headers={
        'Origin': 'http://evil.example', 'Access-Control-Request-Method': 'POST'})
    assert 'Access-Control-Allow-Origin' not in r.headers
    r = client.options('/api/calculate', headers={
        'Origin': 'http://localhost:5173', 'Access-Control-Request-Method': 'POST'})
    assert r.headers.get('Access-Control-Allow-Origin') == 'http://localhost:5173'


def test_rate_limit(monkeypatch):
    monkeypatch.setenv('RATE_LIMIT_PER_MIN', '3')
    from backend.api.app import create_app
    c = create_app().test_client()
    codes = [c.post('/api/calculate', json=CALC).status_code for _ in range(5)]
    assert codes[:3] == [200, 200, 200] and codes[3:] == [429, 429]
