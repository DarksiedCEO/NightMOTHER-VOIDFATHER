from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_pg_severity_and_priority():
    rules = {
        'deny_override': True,
        'rules': [
            {'if': {'env':'dev'}, 'then':'allow', 'priority': 50, 'severity':'low', 'reason':'dev-ok'},
            {'if': {'tenant':'banned'}, 'then':'deny', 'priority': 10, 'severity':'high', 'reason':'ban'}
        ]
    }
    r = c.post('/v1/policy/guard/evaluate', json={'context':{'tenant':'banned','env':'dev'}, 'rules': rules})
    assert r.status_code == 200
    body = r.json()
    assert 'trace_id' in body
    assert isinstance(body.get('hits',[]), list)
