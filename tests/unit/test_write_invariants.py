from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_write_invariants():
    r1 = c.post('/v1/circuit/policy', json={'failure_threshold':4})
    r2 = c.post('/v1/circuit/state/reset', json={'key':'inv'})
    r3 = c.post('/v1/circuit/state/reset-all')
    r4 = c.post('/v1/policy/guard/rules', json={'rules':[]})
    for r in (r1,r2,r3,r4):
        assert r.status_code == 200
