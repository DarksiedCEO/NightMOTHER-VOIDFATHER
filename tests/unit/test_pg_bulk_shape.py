from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_pg_bulk_shape():
    r = c.post('/v1/policy/guard/evaluate/bulk', json={'contexts':[{}]})
    assert r.status_code == 200
    assert isinstance(r.json().get('results', []), list)
