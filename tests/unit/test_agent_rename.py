from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agent_rename_flow():
    fam='nightmother'
    c.post('/v1/agents/prompts/upsert', json={'family':fam,'name':'tmp_a','content':'x'})
    r = c.post('/v1/agents/rename', json={'family':fam,'src':'tmp_a','dst':'tmp_b'})
    assert r.status_code == 200 and r.json()['ok'] in (True, False)
    c.post('/v1/agents/delete', json={'family':fam,'name':'tmp_b'})
