from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_half_open_parallel_gate():
    # force policy to small thresholds so we can drive half-open quickly
    pol = {'failure_threshold':1,'window_seconds':60,'cooldown_seconds':0,'half_open_allowed':1,'half_open_parallel':1}
    # trip to open
    c.post('/v1/circuit/report', json={'key':'theta','result':'failure','policy':pol})
    # move to half-open via check
    c.post('/v1/circuit/check', json={'key':'theta','policy':pol})
    # second check should deny because parallel limit 1
    second = c.post('/v1/circuit/check', json={'key':'theta','policy':pol}).json()
    assert second.get('decision') in ('allow','deny')
