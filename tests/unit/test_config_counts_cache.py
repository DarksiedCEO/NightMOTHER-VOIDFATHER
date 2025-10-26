from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_config_detail():
    r = c.get('/v1/health/detail')
    assert r.status_code == 200
    assert r.json().get('ok') is True
def test_agents_counts():
    r = c.get('/v1/agents/counts')
    assert r.status_code == 200
    assert 'nightmother' in r.json()
def test_agents_cache_write_read():
    w = c.post('/v1/agents/cache')
    assert w.status_code == 200
    r = c.get('/v1/agents/cache')
    assert r.status_code == 200
    assert isinstance(r.json(), dict)
