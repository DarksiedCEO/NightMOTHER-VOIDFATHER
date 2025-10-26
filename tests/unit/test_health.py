import os
os.environ.setdefault('API_TOKEN','dev-token')
from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_livez():
    r = c.get('/livez')
    assert r.status_code == 200
    assert r.json().get('status') == 'ok'
def test_healthz():
    r = c.get('/v1/healthz')
    assert r.status_code == 200
    assert r.json().get('ok') is True
