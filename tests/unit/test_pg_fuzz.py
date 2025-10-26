import random
from fastapi.testclient import TestClient
from api import app
c = TestClient(app)

def test_pg_fuzz_schema_stability():
    rules = {'deny_override': True, 'rules': [{'if':{'env':'prod'}, 'then':'deny', 'priority':1, 'severity':'high'}]}
    for _ in range(25):
        ctx = {
            'tenant': random.choice(['acme','other','x','y']),
            'env':    random.choice(['dev','staging','prod']),
            'region': random.choice(['eu','us','apac','xx'])
        }
        r = c.post('/v1/policy/guard/evaluate', json={'context':ctx, 'rules':rules})
        assert r.status_code == 200
        body = r.json()
        # schema invariants
        for k in ('ok','decision','hits','context'):
            assert k in body
        assert isinstance(body['hits'], list)
