from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_drift_eval():
    r = c.post('/v1/security/drift/evaluate', json={'x':1})
    assert r.status_code == 200
    assert 'ok' in r.json()
