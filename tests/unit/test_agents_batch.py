from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agents_batch():
    body={'items':[{'family':'nightmother','name':'policy_guard','payload':{'x':1}},{'family':'voidfather','name':'circuit_breaker','payload':{}}]}
    r = c.post('/v1/agents/run/batch', json=body, headers={'Authorization':'Bearer dev-token'})
    assert r.status_code in (200,401,403)
