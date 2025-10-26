from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_audit_tail():
    c.get('/v1/ping')
    r = c.get('/v1/audit/tail?n=5')
    assert r.status_code == 200
    assert isinstance(r.json(), list)
