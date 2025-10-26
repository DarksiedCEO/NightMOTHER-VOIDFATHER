from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_audit_search_ping():
    c.get('/v1/ping')
    r = c.get('/v1/audit/search', params={'path':'/v1/ping'})
    assert r.status_code == 200
    assert 'hits' in r.json()
