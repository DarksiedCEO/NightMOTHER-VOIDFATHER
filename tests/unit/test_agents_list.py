from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agents_list_nightmother():
    r = c.get('/v1/agents/list?family=nightmother')
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert 'policy_guard' in r.json()
