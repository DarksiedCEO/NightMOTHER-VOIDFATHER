from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_agent_clone():
    fam='nightmother'
    # create source
    c.post('/v1/agents/prompts/upsert', json={'family':fam,'name':'cl_src','content':'x'})
    r = c.post('/v1/agents/clone', json={'family':fam,'src':'cl_src','dst':'cl_dst'})
    assert r.status_code == 200
    # cleanup best-effort
    c.post('/v1/agents/delete', json={'family':fam,'name':'cl_src'})
    c.post('/v1/agents/delete', json={'family':fam,'name':'cl_dst'})
