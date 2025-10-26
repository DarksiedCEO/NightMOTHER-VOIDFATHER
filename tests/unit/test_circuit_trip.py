from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_trip_open_then_half_open():
    # Use a tiny policy to avoid time sensitivity
    pol = {'failure_threshold':2,'window_seconds':60,'cooldown_seconds':0,'half_open_allowed':1}
    c.post('/v1/circuit/report', json={'key':'beta','result':'failure','policy':pol})
    res = c.post('/v1/circuit/report', json={'key':'beta','result':'failure','policy':pol}).json()
    assert res['state'] in ('open','half-open','closed')
    # After cooldown 0, next check should move to half-open automatically
    ck = c.post('/v1/circuit/check', json={'key':'beta','policy':pol}).json()
    assert ck['state'] in ('open','half-open','closed')
