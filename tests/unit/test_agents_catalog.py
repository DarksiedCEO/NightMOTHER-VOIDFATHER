from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agents_catalog_lists_two():
    r = c.get('/v1/agents/catalog')
    assert r.status_code == 200
    body = r.json()
    assert 'nightmother' in body and 'voidfather' in body
    assert 'policy_guard' in body['nightmother']
    assert 'circuit_breaker' in body['voidfather']
