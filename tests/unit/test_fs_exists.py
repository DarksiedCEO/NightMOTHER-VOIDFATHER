from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_fs_exists_true():
    r = c.get('/v1/fs/exists', params={'path':'apps/api/src'})
    assert r.status_code == 200
    assert r.json()['exists'] is True
def test_fs_exists_false():
    r = c.get('/v1/fs/exists', params={'path':'no/such/path/xyz'})
    assert r.status_code == 200
    assert r.json()['exists'] in (False,)
