from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_disable_enable():
    c.post('/v1/circuit/disable')
    r = c.post('/v1/circuit/check', json={'key':'zeta'})
    assert r.status_code == 200 and r.json().get('decision') == 'allow'
    c.post('/v1/circuit/enable')
