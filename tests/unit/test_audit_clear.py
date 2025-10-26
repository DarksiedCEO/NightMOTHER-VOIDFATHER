from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_audit_clear():
    c.get('/v1/ping')
    r = c.post('/v1/audit/clear')
    assert r.status_code == 200
