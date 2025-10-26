from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_health_components():
    r = c.get('/v1/health/components')
    assert r.status_code == 200 and r.json().get('api') == 'up'
def test_first_last():
    r = c.get('/v1/agents/first-last')
    assert r.status_code == 200 and 'nightmother' in r.json()
def test_verify_policy_guard():
    r = c.get('/v1/agents/verify?family=nightmother&name=policy_guard')
    assert r.status_code == 200 and 'ok' in r.json()
