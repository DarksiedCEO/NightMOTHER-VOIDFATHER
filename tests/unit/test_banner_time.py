from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_banner():
    r = c.get('/v1/banner')
    assert r.status_code == 200
    assert 'banner' in r.json()
def test_time():
    r = c.get('/v1/time')
    assert r.status_code == 200
    assert 'now' in r.json()
