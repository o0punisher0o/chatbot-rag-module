from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_health():
    resp = client.get('/health')
    assert resp.status_code == 200
    assert resp.json().get('status') == 'ok'


def test_ask_exact():
    payload = {'question': 'Как изменить пароль?'}
    resp = client.post('/ask', json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert 'answer' in data and data['score'] >= 0.8


def test_ask_empty():
    resp = client.post('/ask', json={'question': ''})
    assert resp.status_code == 400

