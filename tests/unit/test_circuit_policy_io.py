from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_policy_get_set():
    g = c.get('/v1/circuit/policy'); assert g.status_code == 200
    s = c.post('/v1/circuit/policy', json={'failure_threshold':5}); assert s.status_code == 200
