from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agent_upsert_and_exists():
    fam,name = 'nightmother','temp_agent'
    r = c.post('/v1/agents/prompts/upsert', json={'family':fam,'name':name,'content':'hello'})
    assert r.status_code == 200 and r.json()['ok'] is True
    r = c.post('/v1/agents/scripts/upsert', json={'family':fam,'name':name,'code':'def run(payload):\n    return {\'ok\': True}'})
    assert r.status_code == 200 and r.json()['ok'] is True
    r = c.get('/v1/agents/exists', params={'family':fam,'name':name})
    assert r.status_code == 200 and r.json()['exists'] is True
def test_agent_delete():
    fam,name = 'nightmother','temp_agent'
    r = c.post('/v1/agents/delete', json={'family':fam,'name':name})
    assert r.status_code == 200 and r.json()['ok'] is True
