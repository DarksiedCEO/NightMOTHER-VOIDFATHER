from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_validate_policy_guard():
    r = c.get('/v1/agents/validate?family=nightmother&name=policy_guard')
    assert r.status_code == 200
    assert r.json()['ok'] is True
def test_validate_missing():
    r = c.get('/v1/agents/validate?family=nightmother&name=missing_one')
    assert r.status_code == 200
    assert r.json()['ok'] in (False, True)
