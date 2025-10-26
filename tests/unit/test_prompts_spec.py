from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_prompts_policy_guard():
    r = c.get('/v1/agents/prompts?family=nightmother&name=policy_guard')
    assert r.status_code == 200
    assert r.json().get('exists') in (True, False)
def test_spec_policy_guard():
    r = c.get('/v1/agents/spec?family=nightmother&name=policy_guard')
    assert r.status_code == 200
    assert 'exists' in r.json()
