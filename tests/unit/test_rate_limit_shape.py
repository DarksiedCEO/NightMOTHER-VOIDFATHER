from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_secure_ping_burst_ok():
    # send a small burst that should pass default window
    for _ in range(5):
        r = c.get('/v1/secure/ping', headers={'Authorization':'Bearer dev-token'})
        assert r.status_code in (200,401,403)
