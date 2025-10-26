from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_audit_paths_hist():
    c.get('/v1/ping')
    r = c.get('/v1/audit/paths?n=10')
    assert r.status_code == 200
    assert isinstance(r.json(), dict)
