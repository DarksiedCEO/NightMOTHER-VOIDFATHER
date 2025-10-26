import os
from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_uptime():
    r = c.get('/v1/uptime')
    assert r.status_code == 200
    assert isinstance(r.json().get('uptime_s'), int)
def test_flags_env():
    os.environ['FLAG_TESTING']='1'
    r = c.get('/v1/flags')
    assert r.status_code == 200
    assert 'testing' in r.json().keys()
def test_echo_strict():
    r = c.post('/v1/echo', json={'a':1}, headers={'Content-Type':'application/json'})
    assert r.status_code == 200
    assert r.json()['received'] is True
