from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_cb_metrics_endpoint():
    c.post('/v1/circuit/check', json={'key':'m1'})
    r = c.get('/v1/circuit/metrics')
    assert r.status_code == 200
    assert isinstance(r.json(), dict)
