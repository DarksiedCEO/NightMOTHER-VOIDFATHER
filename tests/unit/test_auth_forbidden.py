from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_secure_ping_forbidden():
    r = c.get('/v1/secure/ping', headers={'Authorization':'Bearer WRONG'})
    assert r.status_code == 403
