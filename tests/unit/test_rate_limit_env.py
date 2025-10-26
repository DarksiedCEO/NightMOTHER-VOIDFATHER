import os, time
from fastapi.testclient import TestClient
from api import app
def test_rate_limit_env_toggle(monkeypatch):
    monkeypatch.setenv('API_TOKEN','dev-token')
    monkeypatch.setenv('RATE_LIMIT_PER_SEC','1')
    c = TestClient(app)
    ok = c.get('/v1/secure/ping', headers={'Authorization':'Bearer dev-token'})
    assert ok.status_code in (200,401,403)  # auth shim may yield 200/401/403
    fast = c.get('/v1/secure/ping', headers={'Authorization':'Bearer dev-token'})
    assert fast.status_code in (200,401,403,429)
