from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_state_reset_flow():
    c.post('/v1/circuit/report', json={'key':'gamma','result':'failure'})
    st = c.get('/v1/circuit/state', params={'key':'gamma'})
    assert st.status_code == 200
    rs = c.post('/v1/circuit/state/reset', json={'key':'gamma'})
    assert rs.status_code == 200
