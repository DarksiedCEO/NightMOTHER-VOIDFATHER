from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_status_ok():
    r = c.get('/v1/status')
    assert r.status_code == 200
    assert r.json().get('ok') is True
def test_agents_search_nm():
    r = c.get('/v1/agents/search?family=nightmother&q=policy')
    assert r.status_code == 200
    assert 'policy_guard' in r.json()
