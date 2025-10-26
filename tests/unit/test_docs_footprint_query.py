from fastapi.testclient import TestClient
from api import app
c = TestClient(app)
def test_docs_footprint():
    r = c.get('/v1/docs/footprint')
    assert r.status_code == 200 and 'health' in r.json()
def test_echo_query():
    r = c.get('/v1/echo/query?x=1&y=2')
    assert r.status_code == 200 and r.json()['query'].get('x') == '1'
