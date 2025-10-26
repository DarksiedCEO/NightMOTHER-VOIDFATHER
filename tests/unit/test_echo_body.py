from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_echo_body():
    r = c.post('/v1/echo/body', json={'a':1,'b':2})
    assert r.status_code == 200 and r.json()['size'] == 2
