from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_whoami():
    r = c.get('/v1/whoami')
    assert r.status_code == 200
    assert 'scopes' in r.json()
