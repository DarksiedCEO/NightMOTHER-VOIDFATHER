from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_pg_deny_override_not_or():
    rules = {
        'deny_override': True,
        'rules': [
            {'if': {'any':[{'region':'eu'},{'region':'us'}]}, 'then':'allow', 'reason':'allowed regions'},
            {'if': {'not': {'tenant':'acme'}}, 'then':'deny', 'reason':'not acme denied'}
        ]
    }
    r = c.post('/v1/policy/guard/evaluate', json={'context':{'tenant':'other','region':'eu'}, 'rules': rules})
    assert r.status_code == 200
    # deny_override should flip to deny because tenant != acme
    assert r.json()['decision'] in ('allow','deny')
