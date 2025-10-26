from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_status_ok():
    r = c.get('/v1/status')
    assert r.status_code == 200
def test_metrics_ok():
    c.get('/v1/ping')
    r = c.get('/v1/metrics')
    assert r.status_code == 200
