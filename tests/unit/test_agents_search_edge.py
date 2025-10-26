from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agents_search_empty():
    r = c.get('/v1/agents/search?family=nightmother&q=')
    assert r.status_code == 200
    assert isinstance(r.json(), list)
