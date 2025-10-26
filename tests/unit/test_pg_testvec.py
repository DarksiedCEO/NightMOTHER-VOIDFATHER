from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_pg_testvec():
    r = c.get('/v1/policy/guard/testvec')
    assert r.status_code == 200
    assert 'cases' in r.json()
