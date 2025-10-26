from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_text_upper():
    r = c.get('/v1/text/upper?x=alpha')
    assert r.status_code == 200 and r.json()['text'] == 'ALPHA'
def test_token_introspect():
    r = c.get('/v1/security/token/introspect', headers={'Authorization':'Bearer dev-token'})
    assert r.status_code == 200 and 'scopes' in r.json()
