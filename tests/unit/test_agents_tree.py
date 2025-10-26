from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agents_tree():
    r = c.get('/v1/agents/tree')
    assert r.status_code == 200
    body = r.json()
    assert 'families' in body and 'agents' in body
