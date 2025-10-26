from fastapi.routing import APIRoute
from api import app
def test_routes_count():
    routes = [r for r in app.routes if isinstance(r, APIRoute)]
    assert len(routes) >= 10
