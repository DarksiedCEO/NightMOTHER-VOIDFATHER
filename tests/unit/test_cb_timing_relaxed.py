from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_relaxed_flow():
    r = c.post('/v1/circuit/check', json={'key':'delta'})
    assert r.status_code == 200
