from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_families():
    r = c.get('/v1/agents/families')
    assert r.status_code == 200
    assert set(r.json()) == {'nightmother','voidfather'}
