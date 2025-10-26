from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_request_id_header_present():
    r = c.get('/livez')
    assert r.status_code == 200
    assert 'X-Request-ID' in r.headers and len(r.headers['X-Request-ID']) > 0
