from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_pg_traces_and_bulk():
    c.post('/v1/policy/guard/evaluate', json={'context':{'tenant':'acme'}})
    t = c.get('/v1/policy/guard/traces?n=3')
    assert t.status_code == 200 and 'traces' in t.json()
    b = c.post('/v1/policy/guard/evaluate/bulk', json={'contexts':[{'tenant':'a'},{'tenant':'b'}]})
    assert b.status_code == 200 and 'results' in b.json()
