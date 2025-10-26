from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_cache_cycle():
    w = c.post('/v1/cache/put', json={'k':'x','v':123}); assert w.status_code == 200
    r = c.get('/v1/cache/get?k=x'); assert r.status_code == 200 and r.json()['value'] == 123
    z = c.post('/v1/cache/clear'); assert z.status_code == 200
def test_math_sum():
    r = c.post('/v1/math/sum', json={'values':[1,2,3]})
    assert r.status_code == 200 and r.json()['sum'] == 6
def test_config_keys():
    r = c.get('/v1/config/keys')
    assert r.status_code == 200 and 'keys' in r.json()
