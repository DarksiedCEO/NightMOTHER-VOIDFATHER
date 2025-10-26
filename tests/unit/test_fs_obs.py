from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_fs_read_small_text():
    # read a known small file
    r = c.get('/v1/fs/read', params={'path':'README.md'})
    assert r.status_code == 200
    assert 'ok' in r.json()
def test_obs_ids():
    c.get('/v1/ping')
    r = c.get('/v1/obs/ids?n=3')
    assert r.status_code == 200
    assert 'ids' in r.json()
