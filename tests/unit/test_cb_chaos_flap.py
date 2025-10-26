from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_cb_flap_under_half_open():
    pol = {'failure_threshold':1,'window_seconds':60,'cooldown_seconds':0,'half_open_allowed':2,'half_open_parallel':1}
    # Trip to OPEN
    c.post('/v1/circuit/report', json={'key':'chaos','result':'failure','policy':pol})
    # Move to HALF-OPEN (probe)
    c.post('/v1/circuit/check',  json={'key':'chaos','policy':pol})
    # Flap: success then failure then success again
    c.post('/v1/circuit/report', json={'key':'chaos','result':'success','policy':pol})
    c.post('/v1/circuit/report', json={'key':'chaos','result':'failure','policy':pol})
    r = c.post('/v1/circuit/check',  json={'key':'chaos','policy':pol})
    assert r.status_code == 200
