from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_kv():
    s = c.post('/v1/kv/set', json={'k':'foo','v':123}); assert s.status_code == 200
    g = c.get('/v1/kv/get?k=foo'); assert g.status_code == 200 and g.json()['value'] == 123
    d = c.post('/v1/kv/del', json={'k':'foo'}); assert d.status_code == 200
