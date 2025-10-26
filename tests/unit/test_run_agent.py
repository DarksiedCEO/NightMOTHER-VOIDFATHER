import os
os.environ.setdefault('API_TOKEN','dev-token')
from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_run_policy_guard():
    r = c.post('/v1/agents/run', json={'family':'nightmother','name':'policy_guard','payload':{'x':1}}, headers={'Authorization':'Bearer dev-token'})
    assert r.status_code == 200
    body = r.json()
    assert body['agent'] == 'nightmother/policy_guard'
    assert body['result'].get('ok') is True
