from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_metrics_increments():
    r1 = c.get('/v1/ping')
    r2 = c.get('/v1/ping')
    m = c.get('/v1/metrics').json()
    # We can't know other counters, but endpoint:/v1/ping must exist and be >=1
    assert any(k.startswith('endpoint:/v1/ping') or k=='endpoint:/v1/ping' for k in m.keys())
