from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_headers_echo():
    r = c.get('/v1/echo/headers', headers={'Authorization':'Bearer dev-token','X-Custom':'x'})
    assert r.status_code == 200
    assert r.json()['seen'] >= 1
def test_config_accept():
    r = c.post('/v1/config/accept', json={'A':1,'b':2})
    assert r.status_code == 200
    assert r.json()['accepted_keys'] == ['A','b']
