from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_bulk_create():
    r = c.post('/v1/agents/bulk-create', json={'family':'nightmother','names':['aa','bb']})
    assert r.status_code == 200
    # cleanup
    c.post('/v1/agents/delete', json={'family':'nightmother','name':'aa'})
    c.post('/v1/agents/delete', json={'family':'nightmother','name':'bb'})
