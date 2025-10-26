import os
os.environ.setdefault('API_TOKEN','dev-token')
from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_secure_ping_requires_auth():
    r = c.get('/v1/secure/ping')
    assert r.status_code == 401
def test_secure_ping_ok():
    tok = os.getenv('API_TOKEN','dev-token')
    r = c.get('/v1/secure/ping', headers={'Authorization': f'Bearer {tok}'})
    assert r.status_code == 200
    assert r.json().get('pong') is True
