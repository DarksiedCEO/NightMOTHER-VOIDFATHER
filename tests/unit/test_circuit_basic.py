from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_circuit_check_and_report_success():
    r1 = c.post('/v1/circuit/check', json={'key':'alpha'})
    assert r1.status_code == 200
    r2 = c.post('/v1/circuit/report', json={'key':'alpha','result':'success'})
    assert r2.status_code == 200
