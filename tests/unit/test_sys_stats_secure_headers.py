from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_system_info():
    r = c.get('/v1/system/info')
    assert r.status_code == 200
    assert 'python' in r.json()
def test_agents_stats():
    r = c.get('/v1/agents/stats')
    assert r.status_code == 200
    assert 'nightmother' in r.json()
def test_secure_echo_headers():
    r = c.get('/v1/secure/echo/headers', headers={'Authorization':'Bearer dev-token','X-Custom':'1'})
    assert r.status_code in (200,401,403)
