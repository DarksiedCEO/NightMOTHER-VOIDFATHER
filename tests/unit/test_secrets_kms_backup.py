from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_secrets_demo():
    r = c.get('/v1/secrets/demo')
    assert r.status_code == 200
def test_kms_rotate():
    r = c.post('/v1/kms/rotate')
    assert r.status_code == 200
    assert 'key' in r.json()
def test_backup_restore():
    b = c.post('/v1/backup?name=unit', json={'a':1})
    assert b.status_code == 200
    r = c.get('/v1/restore?name=unit')
    assert r.status_code == 200
