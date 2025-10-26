from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_flags_set():
    r = c.post('/v1/flags/set', json={'alpha': True, 'beta': False})
    assert r.status_code == 200 and r.json()['ok'] is True
def test_metrics_incr():
    r = c.post('/v1/metrics/incr', json={'key':'custom:test'})
    assert r.status_code == 200 and r.json()['key'] == 'custom:test'
