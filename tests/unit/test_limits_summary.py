from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_limits():
    r = c.get('/v1/limits')
    assert r.status_code == 200 and 'rps' in r.json()
def test_health_summary():
    r = c.get('/v1/health/summary')
    assert r.status_code == 200 and 'agents' in r.json()
