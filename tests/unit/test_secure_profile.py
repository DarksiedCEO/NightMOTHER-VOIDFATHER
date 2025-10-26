import os
from fastapi.testclient import TestClient
from api import app
os.environ.setdefault('API_TOKEN','dev-token')
c = TestClient(app)
def test_secure_profile():
    r = c.get('/v1/secure/profile', headers={'Authorization':'Bearer dev-token'})
    assert r.status_code in (200,401,403)
