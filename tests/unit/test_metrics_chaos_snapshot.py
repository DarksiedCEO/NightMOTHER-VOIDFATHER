from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_metrics_survives_chaos():
    # Kick some endpoints
    c.get('/v1/ping'); c.get('/v1/ping')
    c.get('/v1/metrics')
    r = c.get('/v1/metrics')
    assert r.status_code == 200
    assert isinstance(r.json(), dict)
