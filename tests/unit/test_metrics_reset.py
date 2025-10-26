from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_metrics_reset():
    c.get('/v1/ping')
    before = c.get('/v1/metrics').json()
    r = c.post('/v1/metrics/reset')
    assert r.status_code == 200
    after = c.get('/v1/metrics').json()
    assert isinstance(after, dict)
