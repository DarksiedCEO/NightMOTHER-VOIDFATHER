from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_diag_ping_auth():
    r = c.get('/v1/diag/ping-auth', headers={'Authorization':'Bearer dev-token'})
    assert r.status_code == 200 and r.json()['has_auth'] is True
def test_agents_export_minimal():
    r = c.get('/v1/agents/export?family=nightmother&name=policy_guard')
    assert r.status_code == 200
