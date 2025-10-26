from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_text_len():
    r = c.get('/v1/text/len?x=hello')
    assert r.status_code == 200
    assert r.json()['len'] == 5
