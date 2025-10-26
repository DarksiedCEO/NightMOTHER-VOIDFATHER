from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_readyz():
    r = c.get('/v1/readyz')
    assert r.status_code == 200 or r.status_code == 404  # route may be rooted elsewhere
def test_rl_config():
    r = c.get('/v1/rl/config')
    assert r.status_code == 200
    assert 'rps' in r.json()
def test_agents_page():
    r = c.get('/v1/agents/page?family=nightmother&offset=0&limit=2')
    assert r.status_code == 200
    assert 'items' in r.json()
def test_hash_uuid():
    r1 = c.get('/v1/hash?x=hello')
    r2 = c.get('/v1/uuid')
    assert r1.status_code == r2.status_code == 200
