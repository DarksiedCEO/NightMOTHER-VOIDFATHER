from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_reset_all():
    r = c.post('/v1/circuit/state/reset-all')
    assert r.status_code == 200
